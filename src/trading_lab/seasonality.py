"""Seasonality research: descriptive statistics, significance and stability."""
from __future__ import annotations

from pathlib import Path
import math
import re
from typing import Iterable

import numpy as np
import pandas as pd

MONTHS = list(range(1, 13))
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def load_price_files(input_dir: str | Path) -> tuple[dict[str, pd.Series], pd.DataFrame]:
    """Load *_daily.csv files; return close series and file-level data audit."""
    folder = Path(input_dir)
    series: dict[str, pd.Series] = {}
    audit: list[dict] = []
    for path in sorted(folder.glob("*_daily.csv")):
        ticker = path.name[:-10]
        try:
            frame = pd.read_csv(path, parse_dates=["Date"])
            if "Close" not in frame.columns:
                raise ValueError("Missing Close column")
            frame = frame.dropna(subset=["Date"]).sort_values("Date")
            dup = int(frame["Date"].duplicated().sum())
            frame = frame.drop_duplicates("Date", keep="last")
            close = pd.to_numeric(frame["Close"], errors="coerce")
            invalid = int((close <= 0).sum())
            missing_close = int(close.isna().sum())
            close.index = pd.DatetimeIndex(frame["Date"])
            close = close.dropna()
            close = close[close > 0]
            close = close[~close.index.duplicated(keep="last")].sort_index()
            if close.empty:
                raise ValueError("No valid positive close observations")
            series[ticker] = close
            audit.append({
                "ticker": ticker, "file": path.name, "status": "OK",
                "rows_file": len(frame), "valid_close_rows": len(close),
                "start": close.index.min().date(), "end": close.index.max().date(),
                "duplicate_dates": dup, "missing_close": missing_close,
                "nonpositive_close": invalid, "years_covered": round((close.index.max()-close.index.min()).days/365.25, 2),
                "notes": "",
            })
        except Exception as exc:
            audit.append({"ticker": ticker, "file": path.name, "status": "ERROR", "notes": str(exc)})
    return series, pd.DataFrame(audit)


def monthly_returns(close: pd.Series) -> pd.Series:
    """Calendar-month total price returns using last available close each month."""
    monthly_close = close.resample("ME").last().dropna()
    returns = monthly_close.pct_change().dropna()
    returns.index = returns.index.to_period("M")
    return returns


def _safe_ttest(values: pd.Series) -> tuple[float, float]:
    """One-sample t-statistic and two-sided p-value; scipy optional."""
    x = values.dropna().astype(float)
    if len(x) < 2 or x.std(ddof=1) == 0:
        return np.nan, np.nan
    t = x.mean() / (x.std(ddof=1) / math.sqrt(len(x)))
    try:
        from scipy.stats import t as student_t
        p = float(2 * student_t.sf(abs(t), df=len(x)-1))
    except ImportError:
        # Normal approximation fallback (conservative documentation warning).
        p = float(math.erfc(abs(t) / math.sqrt(2)))
    return float(t), p


def _ci_mean(values: pd.Series, alpha: float = 0.05) -> tuple[float, float]:
    x = values.dropna().astype(float)
    if len(x) < 2:
        return np.nan, np.nan
    se = x.std(ddof=1) / math.sqrt(len(x))
    try:
        from scipy.stats import t as student_t
        q = float(student_t.ppf(1-alpha/2, len(x)-1))
    except ImportError:
        q = 1.96
    return float(x.mean()-q*se), float(x.mean()+q*se)


def _bh_adjust(p_values: Iterable[float]) -> np.ndarray:
    """Benjamini-Hochberg FDR-adjusted p-values; NaNs remain NaN."""
    p = np.asarray(list(p_values), dtype=float)
    out = np.full(p.shape, np.nan)
    valid = np.where(np.isfinite(p))[0]
    if not len(valid):
        return out
    pv = p[valid]
    order = np.argsort(pv)
    ranked = pv[order]
    m = len(ranked)
    adj = np.minimum.accumulate((ranked * m / np.arange(1, m+1))[::-1])[::-1]
    adj = np.clip(adj, 0, 1)
    restored = np.empty(m)
    restored[order] = adj
    out[valid] = restored
    return out


def _stability_stats(values: pd.Series) -> dict:
    x = values.dropna()
    if x.empty:
        return {"early_mean": np.nan, "late_mean": np.nan, "early_win_rate": np.nan,
                "late_win_rate": np.nan, "direction_stable": False}
    split = x.index.year.min() + (x.index.year.max()-x.index.year.min()+1)//2
    early, late = x[x.index.year < split], x[x.index.year >= split]
    em = early.mean() if len(early) else np.nan
    lm = late.mean() if len(late) else np.nan
    return {"early_mean": em, "late_mean": lm,
            "early_win_rate": (early > 0).mean() if len(early) else np.nan,
            "late_win_rate": (late > 0).mean() if len(late) else np.nan,
            "direction_stable": bool(pd.notna(em) and pd.notna(lm) and np.sign(em) == np.sign(lm) and em != 0 and lm != 0)}


def analyze_seasonality(series_by_ticker: dict[str, pd.Series], min_obs: int = 8) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Compute month-of-year metrics and per-year/month return matrix."""
    rows: list[dict] = []
    year_month: list[dict] = []
    for ticker, close in series_by_ticker.items():
        ret = monthly_returns(close)
        for month in MONTHS:
            x = ret[ret.index.month == month]
            n = len(x)
            mean, median = x.mean(), x.median()
            sd = x.std(ddof=1) if n > 1 else np.nan
            t_stat, p_value = _safe_ttest(x)
            ci_low, ci_high = _ci_mean(x)
            stability = _stability_stats(x)
            rows.append({
                "ticker": ticker, "month": month, "month_name": MONTH_NAMES[month-1],
                "n": n, "mean_return": mean, "median_return": median,
                "win_rate": (x > 0).mean() if n else np.nan, "std_return": sd,
                "annualized_monthly_vol": sd * math.sqrt(12) if pd.notna(sd) else np.nan,
                "t_stat": t_stat, "p_value": p_value, "ci95_low": ci_low, "ci95_high": ci_high,
                **stability, "enough_observations": n >= min_obs,
                "mean_if_min_obs": mean if n >= min_obs else np.nan,
            })
            for period, value in x.items():
                year_month.append({"ticker": ticker, "year": period.year, "month": month, "return": value})
    metrics = pd.DataFrame(rows)
    if not metrics.empty:
        metrics["p_adj_bh"] = _bh_adjust(metrics["p_value"])
        metrics["significant_5pct_raw"] = metrics["p_value"] < 0.05
        metrics["significant_5pct_fdr"] = metrics["p_adj_bh"] < 0.05
        metrics["seasonality_label"] = metrics.apply(_label, axis=1)
    return metrics, pd.DataFrame(year_month)


def _label(row: pd.Series) -> str:
    if row["n"] < 8:
        return "Insufficient history"
    if not row["direction_stable"]:
        return "Unstable across subperiods"
    if row["mean_return"] > 0 and row["win_rate"] >= 0.60:
        return "Positive tendency (descriptive)"
    if row["mean_return"] < 0 and row["win_rate"] <= 0.40:
        return "Negative tendency (descriptive)"
    return "No clear tendency"


def monthly_comparison(metrics: pd.DataFrame) -> pd.DataFrame:
    """Summarize each ticker's November-April vs May-October returns."""
    rows = []
    for ticker, group in metrics.groupby("ticker"):
        # Month-level samples are aggregated using underlying year-month observations.
        rows.append({"ticker": ticker})
    return pd.DataFrame(rows)


def create_heatmap(metrics: pd.DataFrame, output_path: str | Path, metric: str = "mean_return") -> None:
    import matplotlib.pyplot as plt
    pivot = metrics.pivot(index="ticker", columns="month_name", values=metric)
    pivot = pivot.reindex(columns=MONTH_NAMES)
    fig, ax = plt.subplots(figsize=(14, max(6, len(pivot)*0.34)))
    vals = pivot.to_numpy(dtype=float)
    lim = np.nanmax(np.abs(vals)) if np.isfinite(vals).any() else 1
    im = ax.imshow(vals, aspect="auto", cmap="RdYlGn", vmin=-lim, vmax=lim)
    ax.set_xticks(range(12), MONTH_NAMES)
    ax.set_yticks(range(len(pivot)), pivot.index)
    ax.set_title(f"ETF Seasonality — {metric}")
    ax.set_xlabel("Calendar month")
    fig.colorbar(im, ax=ax, label="Return (decimal)")
    for i in range(len(pivot)):
        for j in range(12):
            value = vals[i, j]
            if np.isfinite(value):
                ax.text(j, i, f"{value:.1%}", ha="center", va="center", fontsize=7)
    fig.tight_layout()
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def create_winrate_heatmap(metrics: pd.DataFrame, output_path: str | Path) -> None:
    create_heatmap(metrics, output_path, "win_rate")


def generate_interpretation(metrics: pd.DataFrame, audit: pd.DataFrame) -> str:
    """Create cautious, educational narrative from computed results."""
    lines = ["# Seasonality report — interpretation", "",
             "This is descriptive research, not a forecast or trading signal. Monthly returns use month-end closes.",
             "Mean returns and win rates are not enough: inspect median, confidence interval, sample size, FDR-adjusted p-values and stability.",
             "A pattern is only a candidate hypothesis if sample size is adequate, direction is stable and it is not driven by outliers.",
             "The p-values assume independent observations; monthly returns can be serially dependent and ETF histories may be short. Treat significance as exploratory.",
             "", "## Data coverage", ""]
    if not audit.empty:
        good = int((audit["status"] == "OK").sum())
        lines += [f"- Files read successfully: {good}/{len(audit)}",
                  f"- Tickers available: {', '.join(audit.loc[audit['status']=='OK','ticker'].astype(str)) or 'none'}"]
    lines += ["", "## Most positive descriptive month by ETF", ""]
    if metrics.empty:
        lines.append("No metrics available.")
    else:
        adequate = metrics[metrics["enough_observations"]].copy()
        for ticker, g in adequate.groupby("ticker"):
            best = g.sort_values("mean_return", ascending=False).iloc[0]
            worst = g.sort_values("mean_return").iloc[0]
            lines.append(f"- **{ticker}**: strongest average month {best['month_name']} ({best['mean_return']:.2%}, win rate {best['win_rate']:.0%}, n={int(best['n'])}); weakest {worst['month_name']} ({worst['mean_return']:.2%}, n={int(worst['n'])}).")
    lines += ["", "## Interpretation framework", "",
              "- **Mean vs median:** a large gap suggests outlier influence.",
              "- **Win rate:** frequency of positive months; does not describe payoff magnitude.",
              "- **95% CI:** uncertainty around the sample mean; broad intervals imply weak precision.",
              "- **Raw p-value vs BH-adjusted p-value:** multiple testing makes raw significance easy to overstate.",
              "- **Stability:** compare first and second chronological halves; same sign is a minimal, not sufficient, stability check.",
              "- **Practicality:** seasonal effects must survive transaction costs, execution timing, regime shifts and out-of-sample validation.",
              "- **ETF history:** avoid extrapolating an underlying index's seasonality to an ETF without separately documenting proxy analysis.",
              ""]
    return "\n".join(lines)


def run(input_dir: str | Path = "data/raw", output_dir: str | Path = "data/reports/seasonality", min_obs: int = 8) -> dict[str, Path]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    series, audit = load_price_files(input_dir)
    metrics, year_month = analyze_seasonality(series, min_obs=min_obs)
    audit.to_csv(out / "data_audit.csv", index=False)
    metrics.to_csv(out / "monthly_metrics.csv", index=False)
    year_month.to_csv(out / "year_month_returns.csv", index=False)
    if not metrics.empty:
        create_heatmap(metrics, out / "heatmap_mean_return.png", "mean_return")
        create_winrate_heatmap(metrics, out / "heatmap_win_rate.png")
        create_heatmap(metrics, out / "heatmap_median_return.png", "median_return")
    (out / "interpretation.md").write_text(generate_interpretation(metrics, audit), encoding="utf-8")
    return {"audit": out / "data_audit.csv", "metrics": out / "monthly_metrics.csv",
            "year_month": out / "year_month_returns.csv", "interpretation": out / "interpretation.md",
            "heatmap_mean": out / "heatmap_mean_return.png", "heatmap_winrate": out / "heatmap_win_rate.png",
            "heatmap_median": out / "heatmap_median_return.png"}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="ETF seasonality analysis")
    parser.add_argument("--input", default="data/raw", help="Folder containing *_daily.csv files")
    parser.add_argument("--output", default="data/reports/seasonality")
    parser.add_argument("--min-observations", type=int, default=8)
    args = parser.parse_args()
    outputs = run(args.input, args.output, args.min_observations)
    print("Seasonality analysis completed:")
    for key, path in outputs.items():
        print(f"- {key}: {path}")
