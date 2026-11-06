"""Fetch FY2017 fundamentals for a random sample of S&P 500 members (as of 2018-01-02),
twice: as known on 2018-06-30 (first reported) and as known today (latest, incl. restatements).
Works on the PtData free tier (200 requests/day/IP); set PTDATA_API_KEY for Pro limits.
"""
import json, os, random, time, urllib.request, urllib.parse
BASE = "https://api.ptdata.io/v1"
KEY = os.environ.get("PTDATA_API_KEY")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
METRICS = ["revenue", "gross_profit", "operating_income", "net_income", "eps_diluted",
           "total_assets", "stockholders_equity", "operating_cash_flow"]
UNIVERSE_DATE, FIRST, LATEST, FY, N, SEED = "2018-01-02", "2018-06-30", "2026-11-03", 2017, 90, 2017

def get(path, params, cache):
    p = os.path.join(OUT, cache)
    if os.path.exists(p):
        return json.load(open(p))
    url = f"{BASE}/{path}?" + urllib.parse.urlencode(params, doseq=True)
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {KEY}"} if KEY else {})
    try:
        body = urllib.request.urlopen(req, timeout=30).read()
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise SystemExit("rate limited; rerun tomorrow (cached responses are kept)")
        body = json.dumps({"http_error": e.code, "body": e.read().decode()[:500]}).encode()
    open(p, "wb").write(body); time.sleep(0.5)
    return json.loads(body)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    uni = get("index-constituents", {"index": "SP500", "as_of_date": UNIVERSE_DATE}, f"sp500_{UNIVERSE_DATE}.json")
    sample = sorted(random.Random(SEED).sample(sorted(uni["tickers"]), N))
    json.dump(sample, open(os.path.join(OUT, "sample.json"), "w"))
    for t in sample:
        for lbl, d in (("first", FIRST), ("latest", LATEST)):
            get("fundamentals", {"ticker": t, "as_of_date": d, "fiscal_year": FY, "fiscal_period": "FY",
                                 "metrics": METRICS}, f"{t}_{lbl}.json")
        print(t, end=" ", flush=True)
