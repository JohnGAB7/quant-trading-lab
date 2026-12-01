"""Build the public GitHub Pages seasonality dataset from configured ETF candidates."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
import sys
import yaml
import pandas as pd
import yfinance as yf

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from trading_lab.seasonality import analyze_seasonality

def configured():
    cfg=yaml.safe_load((ROOT/"config/settings.yaml").read_text(encoding="utf-8"))
    groups=cfg.get("market",{})
    out=[]
    for group,key in [("Core","core_reference"),("Benchmark","benchmarks"),("Country","countries"),("Factor","factors"),("Theme","themes")]:
        for row in groups.get(key,[]):
            ticker=row.get("ticker") or row.get("market")
            symbol=row.get("yahoo_symbol") or row.get("yahoo_symbol_candidate")
            if ticker and symbol:
                out.append({"ticker":ticker,"name":row.get("name") or row.get("product") or ticker,"group":group,"symbol":symbol,"isin":row.get("isin","")})
    return out

def json_value(value):
    if pd.isna(value):
        return None
    if isinstance(value, bool):
        return value
    if hasattr(value, "item"):
        value=value.item()
    if isinstance(value, (int, float)):
        return float(value)
    return str(value)

def main():
    site=ROOT/"site"; data=site/"data"; raw=ROOT/"data/raw"
    data.mkdir(parents=True,exist_ok=True); raw.mkdir(parents=True,exist_ok=True)
    records=configured(); series={}; audit=[]
    for item in records:
        row={**item,"status":"PENDING","rows":0,"start":None,"end":None,"valid_close_rows":0,"notes":""}
        try:
            hist=yf.Ticker(item["symbol"]).history(period="max",interval="1d",auto_adjust=True,actions=False)
            if hist is None or hist.empty or "Close" not in hist:
                row["status"]="NO_DATA"; row["notes"]="Provider returned empty history"
            else:
                hist=hist.reset_index()
                datecol="Date" if "Date" in hist.columns else hist.columns[0]
                close=pd.to_numeric(hist["Close"],errors="coerce")
                dates=pd.to_datetime(hist[datecol],errors="coerce").dt.tz_localize(None)
                valid=close.notna()&(close>0)&dates.notna()
                hist=hist.loc[valid].copy()
                hist["Date"]=dates.loc[valid].dt.strftime("%Y-%m-%d")
                hist["Close"]=close.loc[valid]
                hist[["Date","Close"]].to_csv(raw/(item["ticker"]+"_daily.csv"),index=False)
                s=pd.Series(hist["Close"].values,index=pd.to_datetime(hist["Date"]),name=item["ticker"]).sort_index()
                s=s[~s.index.duplicated(keep="last")]
                if len(s)<24:
                    row["status"]="SHORT_HISTORY";row["notes"]="Less than 24 valid daily observations"
                else:
                    row["status"]="OK";series[item["ticker"]]=s
                row["rows"]=len(hist);row["valid_close_rows"]=len(s);row["start"]=str(s.index.min().date());row["end"]=str(s.index.max().date())
        except Exception as exc:
            row["status"]="ERROR";row["notes"]=str(exc)[:300]
        audit.append(row); print(item["ticker"],item["symbol"],row["status"],row["rows"])
    metrics, ym=analyze_seasonality(series,min_obs=8)
    byticker={}
    for ticker,grp in metrics.groupby("ticker"):
        byticker[ticker]=[]
        for _,r in grp.sort_values("month").iterrows():
            byticker[ticker].append({k:json_value(v) for k,v in r.items() if k not in ["ticker","month_name"]})
    etfs=[]
    auditmap={x["ticker"]:x for x in audit}
    for item in records:
        a=auditmap[item["ticker"]]
        etfs.append({**item,"status":a["status"],"start":a["start"],"end":a["end"],"months":byticker.get(item["ticker"],[None]*12)})
    start=min((x["start"] for x in audit if x["start"]),default=None)
    end=max((x["end"] for x in audit if x["end"]),default=None)
    payload={"generated_at":datetime.now(timezone.utc).isoformat(),"history_start":start,"history_end":end,"etfs":etfs,"audit":audit}
    (data/"seasonality.json").write_text(json.dumps(payload,ensure_ascii=False,allow_nan=False,indent=2),encoding="utf-8")
    pd.DataFrame(audit).to_csv(data/"audit.csv",index=False)
    metrics.to_csv(data/"monthly_metrics.csv",index=False)
    ym.to_csv(data/"year_month_returns.csv",index=False)
    print("JSON dataset generated:",data/"seasonality.json","| valid series:",len(series),"of",len(records))
if __name__=="__main__": main()
