# ETF Universe Audit — 2026-12-01

Research snapshot; not a buy-list or investment advice. The universe contains 30 candidates, and every candidate may be traded by the scanner if it passes validation and receives a signal. Core is a reference tier, not a trading restriction.

## Universe and provisional provider mappings

| Group | ETF / exposure | ISIN | Xetra / European ticker candidate | Yahoo symbol candidate | Mapping status |
|---|---|---|---|---|---|
| Core | SPDR MSCI ACWI IMI (SPYI) | IE00B3YLTY66 | SPYI | SPYI.DE | Product/listing cross-check; data test pending |
| Core | iShares Core EM IMI (EMIM) | IE00BKM4GZ66 | EMIM | EMIM.AS | Listing/provider candidate; data test pending |
| Core | iShares World Small Cap (IUSN) | IE00BF4RFH31 | IUSN | IUSN.DE | Product/listing cross-check; data test pending |
| Benchmark | SPDR S&P 500 (SPYL) | IE000XZSV718 | SPYL | SPYL.DE | Listing cross-check; data test pending |
| Benchmark | iShares Nasdaq-100 (SXRV) | IE00B53SZB19 | SXRV | SXRV.DE | Listing cross-check; data test pending |
| Benchmark | iShares STOXX Europe 600 (EXSA) | DE0002635307 | EXSA | EXSA.DE | ISIN correction/listing cross-check; data test pending |
| Benchmark | SPDR MSCI World (SPPW) | IE00BFY0GT14 | SPPW | SPPW.DE | Listing cross-check; data test pending |
| Country | Japan — iShares Core MSCI Japan IMI | IE00B4L5YX21 | EUNN | EUNN.DE | Listing cross-check; data test pending |
| Country | China — Franklin FTSE China | IE00BHZRR147 | FLXC | FLXC.DE | Listing cross-check; data test pending |
| Country | Taiwan — Franklin FTSE Taiwan | IE000CM02H85 | FLXT | FLXT.DE | Listing cross-check; data test pending |
| Country | South Korea — Franklin FTSE Korea | IE00BHZRR030 | FLXK | FLXK.DE | Listing cross-check; data test pending |
| Country | India — iShares MSCI India | IE00BZCQB185 | QDV5 | QDV5.DE | Listing cross-check; data test pending |
| Country | UK — iShares MSCI UK Acc | IE00B539F030 | SXR3 | SXR3.DE | Listing cross-check; data test pending |
| Country | Germany — iShares Core DAX | DE0005933931 | EXS1 | EXS1.DE | Listing cross-check; data test pending |
| Country | France — iShares MSCI France | IE00BP3QZJ36 | IS3U | IS3U.DE | Listing cross-check; data test pending |
| Country | Canada — iShares MSCI Canada | IE00B52SF786 | SXR2 | SXR2.DE | Listing cross-check; data test pending |
| Country | Australia — iShares MSCI Australia | IE00B5377D42 | IBC6 | IBC6.DE | Listing cross-check; data test pending |
| Country | Switzerland — Amundi MSCI Switzerland CHF Acc | LU1681044993 | 18MN | 18MN.DE | Listing cross-check; data test pending |
| Country | Brazil — Franklin FTSE Brazil | IE00BHZRQY00 | FLXB | FLXB.DE | Listing cross-check; data test pending |
| Country | Mexico — Xtrackers MSCI Mexico 1C | LU0476289466 | D5BI | D5BI.DE | Listing cross-check; data test pending |
| Country | South Africa — iShares MSCI South Africa | IE00B52XQP83 | IBC4 | IBC4.DE | Corrected listing candidate; data test pending |
| Factor | SPDR US Small Cap Value (ZPRV) | IE00BSPLC413 | ZPRV | ZPRV.DE | Listing cross-check; data test pending |
| Factor | SPDR Europe Small Cap Value (ZPRX) | IE00BSPLC298 | ZPRX | ZPRX.DE | Listing cross-check; data test pending |
| Factor | Xtrackers World Momentum (XDEM) | IE00BL25JP72 | XDEM | XDEM.DE | Listing cross-check; data test pending |
| Theme | iShares Global Semiconductors (SEC0) | IE000I8KRLL9 | SEC0 | SEC0.DE | Product/listing cross-check; data test pending |
| Theme | Xtrackers AI & Big Data (XAIX) | IE00BGV5VN51 | XAIX | XAIX.DE | Listing cross-check; data test pending |
| Theme | iShares Digital Security (LOCK) | IE00BG0J4C88 | L0CK (zero) | L0CK.DE | Listing cross-check; data test pending |
| Theme | iShares S&P 500 IT (QDVE) | IE00B3WJKG14 | QDVE | QDVE.DE | Listing cross-check; data test pending |
| Theme | L&G ROBO Global Robotics (IROB) | IE00BMW3QX54 | IROB | IROB.DE | Listing cross-check; data test pending |
| Theme | HANetf Sprott Uranium Miners (U3O8) | IE0005YK6564 | U3O8 | U3O8.DE | Listing cross-check; data test pending |

**Count:** 3 Core + 4 benchmarks + 14 country ETFs + 3 factors + 6 themes = 30.

## Corrections recorded

- SPYL ISIN corrected to IE000XZSV718.
- EXSA ISIN corrected to DE0002635307.
- Japan Xetra ticker candidate EUNN (not SJPA).
- Canada Xetra ticker candidate SXR2 (not CCAU).
- UK Xetra ticker candidate SXR3 (not CSUK).
- India Xetra ticker candidate QDV5.
- Australia Xetra ticker candidate IBC6 (not IMAU).
- South Africa Xetra ticker candidate IBC4 (not ISFA).
- Switzerland ticker candidate 18MN; share class/fund currency CHF despite EUR trading on Xetra.
- Digital Security ticker is L0CK with a zero, not LOCK.
- China selection is Franklin FTSE China (FLXC), replacing the earlier Xtrackers candidate in the configuration.
- Taiwan and South Korea candidates are Franklin FTSE Taiwan (FLXT) and Franklin FTSE Korea (FLXK).

## What has and has not been validated

**Product identity and listing:** Research cross-checks have been made against issuer factsheets/product pages and ETF listing sources such as justETF and Deutsche Börse. They are provisional research records, not execution checks.

**Not yet validated:** current Yahoo Finance history for every configured symbol, complete historical coverage, adjusted-price behavior, IBKR contract qualification, actual venue/currency availability in the user's account, bid-ask spread, liquidity, broker costs, and trading suitability.

The field `mapping_verified` in configuration should only be promoted after the appropriate evidence is recorded. A successful Yahoo history response is not proof of an IBKR contract or executable liquidity.

## Validation gate

Before full history download or scanner inclusion:
1. Match the fund and ISIN.
2. Select the exact IBKR contract (venue, currency, trading class).
3. Confirm provider symbol and non-empty daily history.
4. Check history length, missing sessions, OHLC validity, adjusted prices and corporate actions.
5. Assess volume, spread, fund size, costs and venue.
6. Review correlation/overlap and theme concentration.

Blocked or unresolved symbols must not be silently substituted. Store the source and date of each validation in the audit report.

## Sources and evidence trail

Research sources used in the preliminary product/listing checks include issuer product pages and factsheets (iShares, SPDR/State Street, Franklin Templeton, Xtrackers, Amundi, HANetf/L&G), Deutsche Börse listings, and justETF product profiles. Provider availability and IBKR qualification are separate checks and are intentionally not claimed as completed.
