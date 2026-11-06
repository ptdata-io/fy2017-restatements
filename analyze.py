"""Compare FY2017 fundamentals as first reported (known 2018-06-30) vs latest (known today)."""
import json, os, csv
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "raw")
from fetch import METRICS
sample = json.load(open(f"{R}/sample.json"))
def load(t, l):
    d = json.load(open(f"{R}/{t}_{l}.json")); return {k: v for k, v in d.get("metrics", {}).items()}
rows = []
for t in sample:
    a, b = load(t, "first"), load(t, "latest")
    for m in METRICS:
        va, vb = a.get(m), b.get(m)
        rows.append(dict(ticker=t, metric=m, first=va and va["value"], latest=vb and vb["value"],
                         first_acc=va and va["source_accession"], latest_acc=vb and vb["source_accession"],
                         latest_known_from=vb and vb["knowledge_from"][:10],
                         pct=((vb["value"] - va["value"]) / abs(va["value"]) * 100) if va and vb and va["value"] else None))
with open(f"{D}/fy2017_first_vs_latest.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
both = {}
for r in rows:
    if r["pct"] is not None: both.setdefault(r["ticker"], {})[r["metric"]] = r
print("tickers with any data both sides:", len(both))
for m in METRICS:
    rs = [r for r in rows if r["metric"] == m and r["pct"] is not None]
    ch = [r for r in rs if abs(r["pct"]) >= 0.5]; ch1 = [r for r in rs if abs(r["pct"]) >= 1]
    print(f"{m:20} n={len(rs):3} moved>=0.5%: {len(ch):2}  >=1%: {len(ch1):2}  >=5%: {sum(abs(r['pct'])>=5 for r in rs)}")
anych = {t for t, ms in both.items() if any(abs(r["pct"]) >= 0.5 for r in ms.values())}
print("companies with any of these lines moved >=0.5%:", len(anych), "of", len(both), sorted(anych))
