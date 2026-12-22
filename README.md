# How often do FY2017 fundamentals change after they're filed?

We pulled FY2017 fundamentals for a random sample of S&P 500 companies twice: **as known on 2018-06-30**, after every company had filed its 10-K, and **as they stand today** (2026-11-03).

![chart](chart.png)

## Findings
- **46 of 86 companies (53%)** now differ by at least 1% on at least one core line, comparing the figures known on June 30, 2018 with today's; **21** differ by 5% or more. Measured from the original 10-Ks instead, at least 47 of 86 moved by 1% or more.
- **Operating income** changed for 29 of 68 companies; **operating cash flow** for 19 of 86. Total assets: 0 of 86 since June 30, 2018. Some companies had already revised their year-end balance sheets by then. Boeing's 2017 total assets went from $92.3B in its 10-K to $112.4B in April 2018, for example, so these counts are on the low side.
- Examples: AMD's 2017 net income went from a $43M profit to a $33M loss; Salesforce's from $180M to $323M; JPMorgan's operating cash flow from -$2.5B to -$10.8B.
- Ranked on operating income / total assets, only **4 of 68** changed quintile. Broad ranks mostly survive; growth, surprise and single-name signals sit on the lines that moved.

Any backtest built on today's restated history uses numbers nobody had at the time.

## Method
- Universe: S&P 500 members as of 2018-01-02 (survivorship-free constituents from PtData).
- Sample: 90 tickers drawn with `random.Random(2017)`; 86 returned FY2017 data (BLK and CI report no single revenue line; PRGO and WRK returned no FY2017 values).
- A line counts as "changed" if the latest value differs from the value known on 2018-06-30 by 1% or more.

### Exclusions (data issues, not restatements)
- **BK net income / diluted EPS:** the first-filed value returned for FY2017 is the three-month Q4 2017 figure from a 10-Q ($1,175M) rather than the full-year figure ($4,090M). This is a data issue, not a restatement, and is excluded. BK's other lines are unaffected.
- **KMB stockholders' equity:** the company's tag switched to include noncontrolling interests in a 2019 10-Q. That's a definition change, not a restatement.

These rows stay in `fy2017_first_vs_latest.csv`, marked in the `excluded` column.

## Reproduce
```bash
pip install matplotlib jupyter
jupyter notebook research1.ipynb     # or: python fetch.py && python analyze.py && python factor.py && python chart.py
```
Cached API responses are in `raw/`, so the notebook runs offline. To refetch, delete `raw/`. It takes about 181 requests, which fits the PtData free tier (200 requests/day, no key needed). Optionally set `PTDATA_API_KEY` for Pro limits.

## Lookahead notebook
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ptdata-io/fy2017-restatements/blob/main/lookahead_leak.ipynb)

[`lookahead_leak.ipynb`](lookahead_leak.ipynb) shows how lookahead bias gets into a fundamentals backtest, using ten large US companies. None of their FY2017 10-Ks had been filed by January 31, 2018, and 16 of the 40 figures later changed by 1% or more. If the API's free daily limit is used up, it falls back to [`lookahead_snapshot.csv`](lookahead_snapshot.csv), a saved copy from December 22, 2026.

## Data
[PtData](https://ptdata.io/?utm_source=github&utm_campaign=research1): point-in-time US equity fundamentals from SEC EDGAR XBRL, over REST and MCP. Each value carries its source accession and the date it became public.

## License
MIT
