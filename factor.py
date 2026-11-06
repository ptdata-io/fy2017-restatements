"""Rank FY2017 profitability (operating income / total assets, net income / total assets)
on first-reported vs latest numbers and count how many names change quintile."""
import csv, collections
EXCLUDE = {("BK", "net_income"), ("BK", "eps_diluted"), ("KMB", "stockholders_equity")}  # see README: data issues, not restatements
rows = [r for r in csv.DictReader(open("fy2017_first_vs_latest.csv")) if (r["ticker"], r["metric"]) not in EXCLUDE]
v = collections.defaultdict(dict)
for r in rows:
    if r["first"] and r["latest"]:
        v[r["ticker"]][r["metric"]] = (float(r["first"]), float(r["latest"]))
def quint(scores):
    s = sorted(scores, key=scores.get); n = len(s)
    return {t: min(4, i * 5 // n) + 1 for i, t in enumerate(s)}
def spearman(a, b):
    ks = list(a); n = len(ks); d2 = sum((a[k] - b[k]) ** 2 for k in ks); return 1 - 6 * d2 / (n * (n * n - 1))
def rank(scores):
    return {t: i for i, t in enumerate(sorted(scores, key=scores.get))}
out = {}
for num in ["operating_income", "net_income"]:
    ts = [t for t in v if num in v[t] and "total_assets" in v[t]]
    f = {t: v[t][num][0] / v[t]["total_assets"][0] for t in ts}
    l = {t: v[t][num][1] / v[t]["total_assets"][1] for t in ts}
    qf, ql = quint(f), quint(l)
    moved = sorted(t for t in ts if qf[t] != ql[t])
    top_f = {t for t in ts if qf[t] == 5}; top_l = {t for t in ts if ql[t] == 5}
    bot_f = {t for t in ts if qf[t] == 1}; bot_l = {t for t in ts if ql[t] == 1}
    rf, rl = rank(f), rank(l)
    print(f"\n{num}/total_assets  n={len(ts)}  changed quintile: {len(moved)} ({len(moved)/len(ts):.0%})  spearman={spearman(rf, rl):.3f}")
    print("  top quintile churn:", sorted(top_f ^ top_l), " bottom churn:", sorted(bot_f ^ bot_l))
    for t in moved: print(f"   {t:5} Q{qf[t]} -> Q{ql[t]}  {f[t]:+.2%} -> {l[t]:+.2%}")
    out[num] = (ts, f, l, qf, ql)
