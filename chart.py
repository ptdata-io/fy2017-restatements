import csv, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
D = os.path.dirname(os.path.abspath(__file__))
EX = {("BK", "net_income"), ("BK", "eps_diluted"), ("KMB", "stockholders_equity")}
rows = [r for r in csv.DictReader(open(f"{D}/fy2017_first_vs_latest.csv")) if r["pct"] and (r["ticker"], r["metric"]) not in EX]
labels = {"operating_income": "Operating income", "operating_cash_flow": "Operating cash flow", "net_income": "Net income",
          "eps_diluted": "Diluted EPS", "gross_profit": "Gross profit", "revenue": "Revenue",
          "stockholders_equity": "Shareholders' equity", "total_assets": "Total assets"}
stats = []
for m in labels:
    rs = [r for r in rows if r["metric"] == m]; c = sum(abs(float(r["pct"])) >= 1 for r in rs)
    stats.append((m, c, len(rs)))
stats.sort(key=lambda s: s[1] / s[2])
anyc = len({r["ticker"] for r in rows if abs(float(r["pct"])) >= 1}); tot = len({r["ticker"] for r in rows})
fig, ax = plt.subplots(figsize=(10, 10), dpi=150); fig.patch.set_facecolor("white")
vals = [c / n * 100 for _, c, n in stats]; y = range(len(stats))
ax.barh(list(y), vals, color="#2e86ab", height=0.62)
for i, ((m, c, n), v) in enumerate(zip(stats, vals)):
    ax.text(v + 1.2, i, f"{v:.0f}%   ({c} of {n})", va="center", ha="left", fontsize=15, color="#222")
ax.set_yticks(list(y)); ax.set_yticklabels([labels[m] for m, _, _ in stats], fontsize=17)
ax.set_xlim(0, 62)
for s in ["top", "right", "left", "bottom"]: ax.spines[s].set_visible(False)
ax.tick_params(axis="x", labelsize=12, colors="#777"); ax.tick_params(axis="y", length=0)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:.0f}%"))
ax.grid(axis="x", color="#eee"); ax.set_axisbelow(True)
fig.text(0.04, 0.955, "How often FY2017 numbers changed after filing", fontsize=24, weight="bold", color="#111")
fig.text(0.04, 0.915, f"Share of companies whose figure today differs by 1% or more from the\noriginal filing. {anyc} of {tot} companies had at least one line move.",
         fontsize=15, color="#555", va="top")
fig.text(0.04, 0.025, f"Source: SEC EDGAR via PtData API. Random sample of {tot} S&P 500 members as of Jan 2, 2018.\nFirst reported = as known on Jun 30, 2018. Latest = as known on Nov 3, 2026.", fontsize=11, color="#888")
fig.text(0.96, 0.025, "ptdata.io", fontsize=13, color="#2e86ab", ha="right", weight="bold")
plt.subplots_adjust(left=0.27, right=0.97, top=0.83, bottom=0.11)
fig.savefig(f"{D}/chart.png"); print(stats, anyc, tot)
