"""Build the public seasonality dashboard using a persistent, incremental ETF price cache."""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import yaml
import yfinance as yf

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from trading_lab.seasonality import analyze_seasonality  # noqa: E402

HISTORY_DIR = ROOT / "data" / "history"
SITE_DATA_DIR = ROOT / "site" / "data"
PRICE_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]
MAX_STALE_DAYS = 14
MIN_VALID_ETFS = 1
MIN_SCANNER_ROWS = 60
MIN_SEASONAL_YEARS = 8
DOWNLOAD_ATTEMPTS = 3
FULL_REFRESH_DAYS = 90


def configured() -> list[dict]:
    cfg = yaml.safe_load((ROOT / "config/settings.yaml").read_text(encoding="utf-8"))
    market = cfg.get("market", {})
    out = []
    for group, key in [
        ("Core", "core_reference"),
        ("Benchmark", "benchmarks"),
        ("Country", "countries"),
        ("Factor", "factors"),
        ("Theme", "themes"),
    ]:
        for row in market.get(key, []):
            ticker = row.get("ticker") or row.get("market")
            symbol = row.get("yahoo_symbol") or row.get("yahoo_symbol_candidate")
            if ticker and symbol:
                out.append({
                    "ticker": str(ticker),
                    "name": row.get("name") or row.get("product") or str(ticker),
                    "group": group,
                    "symbol": str(symbol),
                    "mapping_verified": bool(row.get("mapping_verified", False)),
                })
    return out


def history_path(ticker: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", ticker)
    return HISTORY_DIR / f"{safe}_daily.csv"


def metadata_path(ticker: str) -> Path:
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", ticker)
    return HISTORY_DIR / f"{safe}_metadata.json"


def load_metadata(ticker: str) -> dict:
    path = metadata_path(ticker)
    if not path.exists():
        raise RuntimeError(f"History cache metadata missing for {ticker}; cannot verify provider-symbol identity")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise RuntimeError(f"History cache metadata is unreadable for {ticker}: {exc}") from exc


def normalize_history(frame: pd.DataFrame) -> pd.DataFrame:
    if frame is None or frame.empty:
        return pd.DataFrame(columns=PRICE_COLUMNS)
    frame = frame.reset_index()
    date_col = "Date" if "Date" in frame.columns else frame.columns[0]
    dates = pd.to_datetime(frame[date_col], errors="coerce")
    if getattr(dates.dt, "tz", None) is not None:
        dates = dates.dt.tz_localize(None)
    out = pd.DataFrame({"Date": dates.dt.strftime("%Y-%m-%d")})
    for col in PRICE_COLUMNS[1:]:
        out[col] = pd.to_numeric(frame[col], errors="coerce") if col in frame.columns else pd.NA
    out = out.dropna(subset=["Date", "Close"])
    out = out[out["Close"] > 0]
    return out[PRICE_COLUMNS].drop_duplicates("Date", keep="last").sort_values("Date")


def load_existing(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame(columns=PRICE_COLUMNS)
    try:
        existing = pd.read_csv(path)
        return normalize_history(existing)
    except Exception as exc:
        raise RuntimeError(f"Existing history file cannot be read; refusing to overwrite: {exc}") from exc


def fetch_history(symbol: str, **kwargs) -> pd.DataFrame:
    """Retry transient provider errors and empty responses before giving up."""
    last_error = None
    for attempt in range(DOWNLOAD_ATTEMPTS):
        try:
            frame = yf.Ticker(symbol).history(**kwargs)
            if frame is not None and not frame.empty:
                return frame
            last_error = RuntimeError("Provider returned an empty response")
        except Exception as exc:
            last_error = exc
        if attempt < DOWNLOAD_ATTEMPTS - 1:
            time.sleep(2 ** attempt)
    if isinstance(last_error, RuntimeError) and str(last_error) == "Provider returned an empty response":
        return pd.DataFrame()
    raise RuntimeError(f"History fetch failed after {DOWNLOAD_ATTEMPTS} attempts: {last_error}")


def update_history(item: dict) -> tuple[pd.DataFrame, str]:
    path = history_path(item["ticker"])
    existing = load_existing(path)
    metadata = None
    if existing.empty:
        fetched = fetch_history(item["symbol"], period="max", interval="1d", auto_adjust=True, actions=False)
        mode = "initial_full_history"
        full_refresh = True
    else:
        metadata = load_metadata(item["ticker"])
        cached_symbol = metadata.get("provider_symbol")
        if cached_symbol != item["symbol"]:
            raise RuntimeError(
                f"Cache identity mismatch: cached provider symbol {cached_symbol!r}, configured {item['symbol']!r}. "
                "Delete/rebuild this ticker's cache only after confirming the mapping."
            )
        last_full = pd.to_datetime(metadata.get("last_full_refresh"), utc=True, errors="coerce")
        full_refresh = pd.isna(last_full) or (datetime.now(timezone.utc) - last_full.to_pydatetime()).days >= FULL_REFRESH_DAYS
        if full_refresh:
            fetched = fetch_history(item["symbol"], period="max", interval="1d", auto_adjust=True, actions=False)
            mode = "periodic_full_refresh"
        else:
            last_date = pd.to_datetime(existing["Date"]).max()
            # Overlap by 10 calendar days to revise recent provider values and avoid gaps.
            start = (last_date - timedelta(days=10)).strftime("%Y-%m-%d")
            fetched = fetch_history(item["symbol"], start=start, interval="1d", auto_adjust=True, actions=False)
            mode = "incremental"
    incoming = normalize_history(fetched)
    if incoming.empty:
        if existing.empty:
            raise RuntimeError("Provider returned no history for initial download")
        # Never replace good cache with an empty/failed incremental response.
        return existing, "no_new_data"
    combined = pd.concat([existing, incoming], ignore_index=True)
    combined = normalize_history(combined)
    if combined.empty or combined["Close"].isna().any():
        raise RuntimeError("Merged history failed validation")
    path.parent.mkdir(parents=True, exist_ok=True)
    csv_tmp = path.with_suffix(".csv.tmp")
    combined.to_csv(csv_tmp, index=False)
    csv_tmp.replace(path)
    now = datetime.now(timezone.utc).isoformat()
    meta_out = {
        "ticker": item["ticker"],
        "provider_symbol": item["symbol"],
        "last_full_refresh": now if full_refresh else metadata.get("last_full_refresh"),
        "last_updated": now,
    }
    meta_path = metadata_path(item["ticker"])
    meta_tmp = meta_path.with_suffix(".json.tmp")
    meta_tmp.write_text(json.dumps(meta_out, indent=2), encoding="utf-8")
    meta_tmp.replace(meta_path)
    return combined, mode


def history_eligibility(item: dict, series: pd.Series, today=None) -> tuple[str, str, bool]:
    """Gate research analytics on history quality, not on independent product verification.

    Provider-symbol mappings remain visible as an explicit caveat. They do not suppress
    descriptive analysis of the configured universe; broker/execution use requires a
    separate instrument-identity check.
    """
    if len(series) < MIN_SCANNER_ROWS:
        return "SHORT_HISTORY", f"Less than {MIN_SCANNER_ROWS} daily observations; excluded from scanner", False
    current_date = today or datetime.now(timezone.utc).date()
    age_days = (current_date - series.index.max().date()).days
    if age_days > MAX_STALE_DAYS:
        return "STALE_DATA", f"Latest observation is {age_days} calendar days old", False
    if not item.get("mapping_verified", False):
        return (
            "OK_MAPPING_UNVERIFIED",
            "Included in descriptive research; provider product/listing mapping is not independently verified",
            True,
        )
    return "OK", "", True


def json_value(value):
    if pd.isna(value):
        return None
    if isinstance(value, bool):
        return value
    if hasattr(value, "item"):
        value = value.item()
    if isinstance(value, (int, float)):
        return float(value)
    return str(value)


def validate_payload(payload: dict, expected_count: int) -> None:
    etfs = payload.get("etfs", [])
    audit = payload.get("audit", [])
    if expected_count <= 0 or len(etfs) != expected_count or len(audit) != expected_count:
        raise RuntimeError("Dataset validation failed: ETF/audit count does not match configured universe")
    tickers = [item.get("ticker") for item in etfs]
    if len(set(tickers)) != expected_count or any(not ticker for ticker in tickers):
        raise RuntimeError("Dataset validation failed: missing or duplicate ETF tickers")
    for item in etfs:
        months = item.get("months")
        if not isinstance(months, list) or len(months) != 12:
            raise RuntimeError(f"Dataset validation failed: {item.get('ticker')} must contain 12 monthly rows")
    good = sum(row.get("status") == "OK" for row in audit)
    if good < MIN_VALID_ETFS:
        raise RuntimeError(f"Dataset validation failed: only {good} usable series, minimum {MIN_VALID_ETFS}")



def calculate_scanner_metrics(series: dict[str, pd.Series]) -> dict:
    out = {}
    for ticker, s in series.items():
        close = s.dropna().sort_index().astype(float); last=float(close.iloc[-1])
        def ret(n): return float(last/close.iloc[-n-1]-1) if len(close)>n and close.iloc[-n-1]>0 else None
        r20,r63,r126,r252=ret(20),ret(63),ret(126),ret(252)
        sma={n:float(close.tail(n).mean()) if len(close)>=n else None for n in (20,50,200)}
        trend=sum(last>sma[n] for n in (20,50,200)) if all(sma[n] is not None for n in (20,50,200)) else None
        daily=close.pct_change().dropna(); vol20=float(daily.tail(20).std(ddof=1)*252**.5) if len(daily)>=20 else None
        vol63=float(daily.tail(63).std(ddof=1)*252**.5) if len(daily)>=63 else None
        peak=float(close.tail(252).max()) if len(close)>=20 else None; dd=float(last/peak-1) if peak else None
        score=None
        if r63 is not None and r126 is not None and trend is not None:
            momentum=max(0,min(100,50+250*(.6*r63+.4*r126))); trend_score=trend/3*100
            penalty=min(25,(vol20 or 0)*35)+min(20,abs(min(0,dd or 0))*100)
            score=round(max(0,min(100,.6*momentum+.4*trend_score-penalty)),1)
        out[ticker]={"last_close":last,"last_date":str(close.index[-1].date()),"return_1m":r20,"return_3m":r63,"return_6m":r126,"return_12m":r252,"sma20":sma[20],"sma50":sma[50],"sma200":sma[200],"trend_score":trend,"volatility_20d_ann":vol20,"volatility_63d_ann":vol63,"drawdown_252d":dd,"score":score,"scanner_status":"READY" if score is not None else "INSUFFICIENT_HISTORY","observations":len(close)}
    return out

def main():
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)
    SITE_DATA_DIR.mkdir(parents=True, exist_ok=True)
    records = configured()
    series, audit = {}, []

    for item in records:
        row = {**item, "status": "PENDING", "rows": 0, "start": None, "end": None,
               "valid_close_rows": 0, "update_mode": "", "notes": ""}
        try:
            hist, mode = update_history(item)
            row["update_mode"] = mode
            dates = pd.to_datetime(hist["Date"], errors="coerce")
            close = pd.to_numeric(hist["Close"], errors="coerce")
            valid = dates.notna() & close.notna() & (close > 0)
            hist = hist.loc[valid].copy()
            dates, close = dates.loc[valid], close.loc[valid]
            s = pd.Series(close.values, index=dates, name=item["ticker"]).sort_index()
            s = s[~s.index.duplicated(keep="last")]
            row["rows"] = len(hist)
            row["valid_close_rows"] = len(s)
            row["start"] = str(s.index.min().date()) if len(s) else None
            row["end"] = str(s.index.max().date()) if len(s) else None
            status, notes, eligible = history_eligibility(item, s)
            row["status"] = status
            row["notes"] = notes
            if eligible:
                series[item["ticker"]] = s
            print(f'{item["ticker"]} {item["symbol"]} {row["status"]} {row["rows"]} ({mode})')
        except Exception as exc:
            row["status"] = "ERROR"
            row["notes"] = str(exc)[:300]
            print(f'{item["ticker"]} {item["symbol"]} ERROR: {row["notes"]}')
        audit.append(row)

    valid_count = len(series)
    if valid_count < MIN_VALID_ETFS:
        raise RuntimeError("No usable ETF price series found; cannot build scanner dataset.")

    seasonal_series = {k: v for k, v in series.items() if len(v) >= 252 * MIN_SEASONAL_YEARS}
    metrics, year_month = analyze_seasonality(seasonal_series, min_obs=8) if seasonal_series else (pd.DataFrame(), pd.DataFrame())
    scanner = calculate_scanner_metrics(series)
    by_ticker = {}
    if not metrics.empty:
        for ticker, group in metrics.groupby("ticker"):
            by_ticker[ticker] = [
                {k: json_value(v) for k, v in r.items() if k not in ["ticker", "month_name"]}
                for _, r in group.sort_values("month").iterrows()
            ]

    audit_map = {r["ticker"]: r for r in audit}
    etfs = []
    for item in records:
        a = audit_map[item["ticker"]]
        # No ISIN or broker-specific contract data belongs in this public market-analysis site.
        etfs.append({**item, "status": a["status"], "start": a["start"], "end": a["end"],
                     "months": by_ticker.get(item["ticker"], [None] * 12)})

    starts = [r["start"] for r in audit if r["start"]]
    ends = [r["end"] for r in audit if r["end"]]
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "history_start": min(starts, default=None),
        "history_end": max(ends, default=None),
        "etfs": etfs,
        "scanner": scanner,
        "price_history": {ticker: [{"date": str(idx.date()), "close": float(value)} for idx, value in s.tail(252).items()] for ticker, s in series.items()},
        "audit": audit,
    }
    validate_payload(payload, expected_count=len(records))
    json_path = SITE_DATA_DIR / "seasonality.json"
    json_tmp = json_path.with_suffix(".json.tmp")
    json_tmp.write_text(json.dumps(payload, ensure_ascii=False, allow_nan=False, indent=2), encoding="utf-8")
    json_tmp.replace(json_path)
    for frame, filename in [
        (pd.DataFrame(audit), "audit.csv"),
        (metrics, "monthly_metrics.csv"),
        (year_month, "year_month_returns.csv"),
    ]:
        target = SITE_DATA_DIR / filename
        temporary = target.with_suffix(target.suffix + ".tmp")
        frame.to_csv(temporary, index=False)
        temporary.replace(target)
    print(f"Dataset generated. Valid and fresh series: {len(series)} / {len(records)}")


if __name__ == "__main__":
    main()
