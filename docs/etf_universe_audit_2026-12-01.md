# ETF Universe — Online Audit (preliminary)

Research date: 2026-12-01. This is a preliminary web-source audit of products visible in the user's IBKR watchlist. Listings, TER, fund assets and ticker codes can vary by share class/venue and date. **The exact IBKR contract (ISIN + exchange + trading currency) still needs verification in the user's IBKR instrument details.** This is a scanner universe, not a buy list.

## Core priority

| IBKR watchlist symbol | Product | ISIN | TER | AUM reported | Status / rationale |
|---|---|---|---:|---:|---|
| SPPW | SPDR MSCI World UCITS ETF Acc | IE00BFY0GT14 | 0.12% | ~€18bn | Core developed markets; EUR Xetra listing verified |
| EMIM | iShares Core MSCI Emerging Markets IMI Acc | IE00BKM4GZ66 | 0.18% | ~€39-40bn | Core emerging markets, large/mid/small; Amsterdam ticker shown as EMIM |
| IUSN | iShares MSCI World Small Cap | IE00BF4RFH31 | 0.35% | ~€7.9bn | Developed-market small caps; large fund |

## Broad benchmarks / regional candidates

| Symbol from watchlist | Exposure | Preliminary note |
|---|---|---|
| SPYI | SPDR MSCI ACWI IMI Acc | Global developed + emerging, including small caps; TER 0.17%; Xetra EUR ticker verified |
| SPYL | SPDR S&P 500 Acc | TER 0.03%; Xetra EUR listing verified |
| SXRV | iShares Nasdaq-100 | Confirm exact share class, listing, currency and whether the IBKR symbol maps to unhedged or hedged version |
| EUN2 | EURO STOXX 50 | Confirm ISIN/listing |
| EXSA | STOXX Europe 600 | Confirm ISIN/listing |
| XNKY | Japan exposure | Exact product/ISIN mapping pending |
| IIND | India exposure | Exact product/ISIN mapping pending |

## Factor candidates

| Symbol | Product | ISIN | TER | AUM | Preliminary view |
|---|---|---|---:|---:|---|
| ZPRV | SPDR MSCI USA Small Cap Value Weighted | IE00BSPLC413 | 0.30% | ~€0.9bn | Useful US small/value factor |
| ZPRX | SPDR MSCI Europe Small Cap Value Weighted | IE00BSPLC298 | 0.30% | ~€0.83bn | Useful Europe small/value factor |
| XDEM | Xtrackers MSCI World Momentum 1C | IE00BL25JP72 | 0.25% | ~€2bn | Direct momentum factor; strong candidate for scanner comparison |

## Tactical themes

| Symbol | Product | ISIN | TER | AUM | Preliminary view |
|---|---|---|---:|---:|---|
| SEC0 | iShares MSCI Global Semiconductors Acc | IE000I8KRLL9 | 0.35% | ~€5-6bn | Semiconductors; Xetra EUR symbol SEC0 confirmed |
| XAIX | Xtrackers Artificial Intelligence & Big Data 1C | IE00BGV5VN51 | 0.35% | ~€8bn | AI/Big Data, global thematic |
| LOCK | iShares Digital Security Acc | IE00BG0J4C88 | 0.40% | ~€1.7bn | Cybersecurity/digital security; Xetra EUR ticker LOCK confirmed |
| QDVE | iShares S&P 500 Information Technology Acc | IE00B3WJKG14 | 0.15% | ~€17-18bn | US IT sector; liquid large fund, but overlap with Nasdaq/semis |
| IROB | L&G ROBO Global Robotics & Automation | IE00BMW3QX54 | 0.80% | ~€1.5bn | Robotics exposure; high TER, still useful for tactical research |
| U3O8 | HANetf Sprott Uranium Miners Acc | IE0005YK6564 | 0.85% | ~€0.32-0.37bn | Uranium miners; small fund and high TER, high volatility candidate |
| ZPRR | SPDR Russell 2000 US Small Cap | IE00BJ38QD84 | 0.30% | ~€4.1-4.8bn | US small-cap broad exposure |

## Potential duplicates and exclusions

- **SPPW vs XDWD vs IWDA**: all MSCI World developed-market exposures. Keep SPPW as core due to 0.12% TER and strong fund size; avoid keeping multiple near-identical World ETFs in the 20-instrument scanner unless used as execution/liquidity comparisons.
- **SPYI vs VWCE vs WEBN vs SPYY**: broad global all-country products overlap substantially. SPYI is preferred for the requested ACWI IMI exposure including small caps; WEBN is a very-low-TER alternative, but its underlying index and exposure differ. Avoid stacking multiple global ETFs in the scanner.
- **SPYL vs SXR8**: both S&P 500 exposure; SPYL TER 0.03% and SXR8 is an iShares listing of the same index family. Keep SPYL for comparison unless IBKR liquidity/spread makes SXR8 superior.
- **SXRV vs QDVE vs SEC0 vs XAIX**: high common US mega-cap/technology exposure. Scanner should calculate correlations and overlapping holdings; these are not independent diversification opportunities.
- **IROB** has a high TER of 0.80%; it remains a thematic candidate only because sector movement may be relevant to active trading.
- **U3O8** TER 0.85% and fund size comparatively modest; treat as volatile tactical research instrument, not core.

## Initial working 20

1. SPPW — core developed World
2. EMIM — core Emerging Markets IMI
3. IUSN — core developed small caps
4. SPYI — global ACWI IMI benchmark
5. SPYL — S&P 500
6. SXRV — Nasdaq-100 (mapping check)
7. EUN2 — Euro Stoxx 50 (mapping check)
8. EXSA — STOXX Europe 600 (mapping check)
9. XNKY — Japan (mapping check)
10. IIND — India (mapping check)
11. ZPRV — US Small Cap Value
12. ZPRX — Europe Small Cap Value
13. XDEM — World Momentum
14. SEC0 — Semiconductors
15. XAIX — AI & Big Data
16. LOCK — Cybersecurity/Digital Security
17. QDVE — US Information Technology
18. IROB — Robotics/Automation
19. U3O8 — Uranium miners
20. ZPRR — Russell 2000

This is a provisional shortlist; complete the ISIN, exact IBKR venue/currency, Yahoo symbol mapping, spread/liquidity and data-history audit before making it the final universe.

## Sources consulted

- SPDR official SPPW factsheet/listings: https://www.ssga.com/uk/en_gb/intermediary/etfs/spdr-msci-world-ucits-etf-sppw-gy
- SPDR official SPYL factsheet/listings: https://www.ssga.com/lu/en_gb/intermediary/etfs/state-street-spdr-sp-500-ucits-etf-acc-spyl-gy
- SPDR official SPYI listings: https://www.ssga.com/fr/fr/institutional/etfs/spdr-msci-acwi-imi-ucits-etf-spyi-gy
- justETF SPPW: https://www.justetf.com/en-be/etf-profile.html?isin=IE00BFY0GT14
- justETF EMIM: https://www.justetf.com/fr-be/etf-profile.html?isin=IE00BKM4GZ66
- justETF IUSN: https://www.justetf.com/en-fr/etf-profile.html?isin=IE00BF4RFH31
- justETF ZPRV: https://www.justetf.com/en-be/etf-profile.html?isin=IE00BSPLC413
- justETF ZPRX: https://www.justetf.com/fr-be/etf-profile.html?isin=IE00BSPLC298
- justETF ZPRR: https://www.justetf.com/fr-be/etf-profile.html?isin=IE00BJ38QD84
- justETF XDEM: https://www.justetf.com/en-be/etf-profile.html?isin=IE00BL25JP72
- justETF SEC0: https://www.justetf.com/fr-be/etf-profile.html?isin=IE000I8KRLL9
- justETF XAIX: https://www.justetf.com/fr-be/etf-profile.html?isin=IE00BGV5VN51
- justETF LOCK: https://www.justetf.com/en-be/etf-profile.html?isin=IE00BG0J4C88
- justETF QDVE: https://www.justetf.com/en-fr/etf-profile.html?isin=IE00B3WJKG14
- justETF IROB: https://www.justetf.com/en-fr/etf-profile.html?isin=IE00BMW3QX54
- justETF U3O8: https://www.justetf.com/en/etf-profile.html?isin=IE0005YK6564
- justETF XDWD: https://www.justetf.com/fr-be/etf-profile.html?isin=IE00BJ0KDQ92
- justETF IWDA: https://www.justetf.com/en-be/etf-profile.html?isin=IE00B4L5Y983
- justETF WEBN: https://www.justetf.com/en/etf-profile.html?isin=IE0003XJA0J9
