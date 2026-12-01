# Quant Trading Lab Web

Static educational dashboard deployed with GitHub Pages.

## Workflow
- Manual run: Actions → Build and Deploy Quant Trading Lab → Run workflow.
- Scheduled run: every Monday at 06:17 UTC.
- GitHub Actions fetches configured Yahoo Finance candidate histories, builds monthly statistics, writes public JSON/CSV files under `site/data`, then deploys the site.

## Enable GitHub Pages
Repository Settings → Pages → Build and deployment → Source: **GitHub Actions**. The first deployment requires this setting and repository Pages permissions.

## Data interpretation
Yahoo availability is a provider check only. ETF mappings are still candidates; this site does not confirm IBKR contracts, liquidity, spreads or execution access. Failed/short history remains visible in audit table and is not silently replaced. Dataset is research-only.
