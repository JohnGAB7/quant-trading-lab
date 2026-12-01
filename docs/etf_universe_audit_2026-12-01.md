# ETF Universe Audit — 2026-12-01 (updated)

Research snapshot, not investment advice or a buy-list. The 30 ETF candidates are all potentially tradable; Core is a reference tier only. Current holdings reported by user: SPYI, EMIM, SEC0 (weights not provided).

## Core reference
| Role | Product | ISIN | Provider candidate | Status |
|---|---|---|---|---|
| Core | SPDR MSCI ACWI IMI Acc (SPYI) | IE00B3YLTY66 | SPYI.DE | Reference + tradable |
| Satellite | iShares Core Emerging Markets IMI (EMIM) | IE00BKM4GZ66 | EMIM.AS | Reference + tradable |
| Satellite | iShares MSCI World Small Cap (IUSN) | IE00BF4RFH31 | IUSN.DE | Reference + tradable |
| Current thematic holding | iShares MSCI Global Semiconductors (SEC0) | IE000I8KRLL9 | SEC0.DE | Holding + tradable |

## Broad benchmarks (4)
| Ticker | Exposure | Candidate ISIN | Provider symbol | Verification |
|---|---|---|---|---|
| SPYL | S&P 500 | IE000XZSVS5 | SPYL.DE | Pending |
| SXRV | Nasdaq-100 | IE00B53SZB19 | SXRV.DE | Pending |
| EXSA | STOXX Europe 600 | DE000A0Q4RZ4 | EXSA.DE | Pending |
| SPPW | MSCI World | IE00BFY0GT14 | SPPW.DE | Pending |

## Country candidates (14)
| Market | Product candidate | ISIN | Ticker candidate | Status |
|---|---|---|---|---|
| Japan | iShares Core MSCI Japan IMI | IE00B4L5YX21 | SJPA | Confirm exact listing |
| China | Xtrackers MSCI China 1C | LU0514695690 | XCS6 | Confirm listing |
| Taiwan | Franklin FTSE Taiwan | IE000CM02H85 | FLXT | Confirm |
| South Korea | Franklin FTSE Korea | IE00BHZRR030 | FLXK | Confirm |
| India | iShares MSCI India | IE00BZCQB185 | QDV5 | Confirm |
| UK | iShares MSCI UK | — | CSUK | ISIN/listing pending |
| Germany | iShares Core DAX | DE0005933931 | EXS1 | Confirm |
| France | Broad France UCITS ETF | — | — | Product selection pending |
| Canada | iShares MSCI Canada | IE00B52SF786 | CCAU | Confirm |
| Australia | iShares MSCI Australia | IE00B5377D42 | IMAU | Confirm |
| Switzerland | Broad Swiss ETF | — | — | Product selection pending |
| Brazil | Franklin FTSE Brazil | IE00BHZRQY00 | FLXB | Confirm |
| Mexico | Xtrackers MSCI Mexico 1C | LU0476289466 | D5BI | Confirm |
| South Africa | iShares MSCI South Africa | IE00B52XQP83 | ISFA | Confirm |

## Factors (3)
- ZPRV — SPDR MSCI USA Small Cap Value Weighted, IE00BSPLC413
- ZPRX — SPDR MSCI Europe Small Cap Value Weighted, IE00BSPLC298
- XDEM — Xtrackers MSCI World Momentum, IE00BL25JP72

## Themes (6)
| Candidate | ISIN | Provider symbol | Caution |
|---|---|---|---|
| SEC0 — iShares Global Semiconductors | IE000I8KRLL9 | SEC0.DE | Cyclical/concentrated |
| XAIX — Xtrackers AI & Big Data | IE00BGV5VN51 | XAIX.DE | Tech/semis overlap |
| LOCK — iShares Digital Security | IE00BG0J4C88 | L0CK.DE (zero) | Verify symbol |
| QDVE — iShares S&P 500 IT | IE00B3WJKG14 | QDVE.DE | US tech concentration |
| IROB — L&G ROBO Global Robotics | IE00BMW3QX54 | IROB.DE | Verify listing/fees |
| U3O8 — Sprott Uranium Miners | IE0005YK6564 | U3O8.DE | Volatile/smaller fund |

## Preliminary online checks
- iShares Core MSCI Japan IMI lists SJPA and Xetra SXR5 (EUR); exact listing must be selected by ISIN in IBKR.
- Xtrackers product listings corroborate China XCS6 (LU0514695690), Korea XMKO (LU0292100046), Mexico D5BI (LU0476289466), Taiwan XMTW (LU0292109187). These are alternative candidates to the Franklin products above; compare fees, size, liquidity, history, currency and venue before selecting.
- Franklin FTSE Korea FLXK and iShares South Africa ISIN IE00B52XQP83 appear in ETF listings.
- XAIX, L0CK (zero), 2B76 (iShares Automation & Robotics) and QDVE are cross-checked in public ETF listings. SEC0 identity and ISIN previously verified.
- Sources: iShares product/listings (https://www.ishares.com/); Xtrackers ETF product overview (https://etf.deutsche-am.com/); justETF ETF lists (https://www.justetf.com/); UCITS-ETFs listing (https://www.ucits-etfs.com/equity-etfs/).

## Universe count
3 Core + 4 broad benchmarks + 14 countries + 3 factors + 6 themes = 30 candidates.

## Gate before data downloads or trade consideration
Confirm fund/ISIN, IBKR contract, exchange, currency, Yahoo/provider symbol, available history, adjusted prices/corporate actions, spread, liquidity and fees. Unresolved instruments are blocked from download. Correlation and overlap must be considered.

## Audit update — verified country selections (2026-12-01)

- **France:** iShares MSCI France UCITS ETF, ISIN IE00BP3QZJ36; Xetra EUR ticker IS3U; provider candidate IS3U.DE. Preliminary listing and product data cross-checked via justETF.
- **Switzerland:** Amundi MSCI Switzerland UCITS ETF CHF Acc, ISIN LU1681044993; Xetra EUR Bloomberg ticker 18MN GY; provider candidate 18MN.DE. This is a CHF-denominated fund/share class trading in EUR on Xetra; currency exposure is not hedged merely by EUR trading.
- **China:** Franklin FTSE China UCITS ETF, ISIN IE00BHZRR147; Xetra EUR ticker FLXC; provider candidate FLXC.DE. Product data indicates accumulating, physical, TER 0.19%, inception 2019; provisional replacement for prior Xtrackers candidate.
- **Taiwan:** Franklin FTSE Taiwan UCITS ETF, ISIN IE000CM02H85; Xetra EUR ticker FLXT. Provider ticker still requires direct data-provider validation.
- **South Korea:** Franklin FTSE Korea UCITS ETF, ISIN IE00BHZRR030; Xetra EUR ticker FLXK. Provider ticker still requires direct data-provider validation.

These are product/listing cross-checks, not confirmation of IBKR contracts or provider historical-data symbols. Mapping validation remains false until the data provider and IBKR contract are confirmed.


## Correction and validation — broad benchmarks and Canada (2026-12-01)

- **SPYL:** corrected ISIN to IE000XZSV718. Xetra ticker SPYL, EUR trading currency, provider Reuters RIC SPYL.DE; accumulation, TER 0.03%, inception 31-Oct-2023. Official SSGA factsheet/listings cross-checked.
- **EXSA:** corrected ISIN to DE0002635307 for iShares STOXX Europe 600 UCITS ETF (DE), Xetra ticker EXSA, EUR. The prior ISIN in config was incorrect.
- **SXRV:** confirmed ISIN IE00B53SZB19, Xetra ticker SXRV, EUR, provider candidate SXRV.DE.
- **SPPW:** confirmed ISIN IE00BFY0GT14, Xetra primary ticker SPPW, EUR, provider RIC SPPW.DE; accumulating, TER 0.12%.
- **Canada:** iShares MSCI Canada UCITS ETF, ISIN IE00B52SF786; Xetra ticker SXR2 (EUR), provider candidate SXR2.DE. CCAU is not the Xetra ticker; it is a USD LSE listing, while CCAU.AS is the Amsterdam Reuters code.

Sources consulted: SSGA official factsheets/listings for SPYL and SPPW; Deutsche Börse/justETF listing pages for SXRV and EXSA; BlackRock listing table for Canada. These product/listing checks do not prove IBKR contract availability or Yahoo Finance history. Mapping gates remain pending where indicated.


## Country listings — UK, India, Australia (2026-12-01)

- **UK:** iShares MSCI UK UCITS ETF Acc, ISIN IE00B539F030; Xetra EUR ticker SXR3; provider candidate SXR3.DE. CSUK is a different listing ticker (LSE GBP / Amsterdam USD).
- **India:** iShares MSCI India UCITS ETF USD Acc, ISIN IE00BZCQB185; Xetra EUR ticker QDV5; provider candidate QDV5.DE. TER 0.65%, accumulating, physical; fund size shown around EUR 4.4–5.2bn across current listing snapshots (dates differ).
- **Australia:** iShares MSCI Australia UCITS ETF, ISIN IE00B5377D42; Xetra EUR ticker IBC6; provider candidate IBC6.DE. Prior IMAU mapping was incorrect for Xetra.

Sources: Deutsche Börse and justETF listings. Provider symbol and IBKR contract still require direct confirmation.


## Country listings — Japan, Brazil, Mexico (2026-12-01)

- **Japan:** iShares Core MSCI Japan IMI, ISIN IE00B4L5YX21. Xetra EUR ticker **EUNN** (not SJPA); provider candidate EUNN.DE. Other venues use different tickers, including SJPA at Milan.
- **Brazil:** Franklin FTSE Brazil, ISIN IE00BHZRQY00; Xetra EUR ticker FLXB; provider candidate FLXB.DE. Official Franklin listing information corroborates.
- **Mexico:** Xtrackers MSCI Mexico UCITS ETF 1C, ISIN LU0476289466; Xetra EUR ticker D5BI; provider candidate D5BI.DE. TER 0.65%, accumulating, physical; fund size approximately EUR 310m in current justETF snapshot.

Sources: justETF and official Franklin factsheet/listing data. Exact IBKR contract, provider history, and spread/liquidity remain to be tested.


## Validation — Taiwan, Korea, South Africa, Germany (2026-12-01)

- **Taiwan:** Franklin FTSE Taiwan UCITS ETF, ISIN IE000CM02H85. Xetra EUR ticker FLXT; Reuters RIC FLXT.DE. TER 0.19%, accumulating, physical; fund size approx EUR 1.1–1.2bn across current snapshots. Mapping candidate FLXT.DE confirmed at product/listing level.
- **South Korea:** Franklin FTSE Korea UCITS ETF, ISIN IE00BHZRR030. Xetra EUR ticker FLXK; Reuters RIC FLXK.DE. TER 0.09%, accumulating, physical; fund size around EUR 4.1bn (justETF snapshot). Mapping candidate FLXK.DE confirmed.
- **South Africa:** iShares MSCI South Africa UCITS ETF, ISIN IE00B52XQP83. Xetra EUR ticker **IBC4**, Reuters RIC IBC4.DE. Previous candidate ISFA was incorrect for Xetra; config corrected to IBC4.DE.
- **Germany:** iShares Core DAX UCITS ETF (DE), ISIN DE0005933931, Xetra EUR ticker EXS1 confirmed.

Sources: Franklin Templeton product pages/factsheets and justETF listing profiles; Deutsche Börse and justETF for EXS1; justETF for South Africa. These validate product/listing identity and provider symbol, not IBKR contract availability or actual historical data quality.


## Validation — factors and thematic listings (2026-12-01)

- **ZPRV:** SPDR MSCI USA Small Cap Value Weighted, ISIN IE00BSPLC413; Xetra EUR ticker ZPRV; Reuters RIC ZPRV.DE. TER 0.30%, accumulating, optimised physical replication.
- **ZPRX:** SPDR MSCI Europe Small Cap Value Weighted, ISIN IE00BSPLC298; Xetra EUR ticker ZPRX; Reuters RIC ZPRX.DE. TER 0.30%, accumulating, optimised physical replication.
- **XDEM:** Xtrackers MSCI World Momentum UCITS ETF 1C, ISIN IE00BL25JP72; Xetra EUR ticker XDEM; Reuters RIC XDEM.DE. TER 0.25%, accumulating.
- **XAIX:** Xtrackers Artificial Intelligence & Big Data UCITS ETF 1C, ISIN IE00BGV5VN51; Xetra EUR ticker XAIX; Reuters RIC XAIX.DE. Factsheet shows 0.35% fee, physical replication, accumulating.
- **LOCK:** iShares Digital Security UCITS ETF USD Acc, ISIN IE00BG0J4C88; Xetra ticker **L0CK** (zero), Reuters RIC L0CK.DE. TER 0.40%, accumulating.
- **QDVE:** iShares S&P 500 Information Technology Sector UCITS ETF USD Acc, ISIN IE00B3WJKG14; Xetra EUR ticker QDVE; Reuters RIC QDVE.DE.
- **IROB:** L&G ROBO Global Robotics and Automation UCITS ETF, ISIN IE00BMW3QX54; Xetra EUR ticker IROB; Reuters RIC IROB.DE. (Ticker ROBO is used on other exchanges; avoid venue confusion.)
- **U3O8:** HANetf Sprott Uranium Miners UCITS ETF Acc, ISIN IE0005YK6564; Xetra EUR ticker U3O8; Reuters RIC U3O8.DE. TER 0.85%, accumulating, physical; fund size approx EUR 324m in snapshot.
- **SEC0:** iShares MSCI Global Semiconductors UCITS ETF USD Acc, ISIN IE000I8KRLL9; Xetra EUR ticker SEC0; Reuters RIC SEC0.DE confirmed.

Sources: State Street official product/listing information; Xtrackers factsheet and justETF listings; iShares and justETF; HANetf/justETF. Product/listing identity is cross-checked, but provider data availability, IBKR contract, history completeness, and executable liquidity are still separate validation gates.
