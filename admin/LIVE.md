---
Live record since the first live decision (2026-10-09). Never use these numbers to tune rules.
Update every weekly run from docs/data (weekly_history, live_vs_sp500, demo_value, free_money_live).
---
# Live record

| Week decided | Pick | Pick 1w % | MSCI World 1w % | S&P 500 ETF 1w % | Demo value € | Deposited € | Same deposits in World € |
|---|---|---|---|---|---|---|---|
| 2026-10-09 | MSCI World (new rule; old rule had published MSCI Emerging Markets) | — | — | — | 993.15 | 1,000 | 1,000 |
| 2026-10-16 | MSCI World (unchanged) | −0.84 | −0.84 | −1.40 | 1,941.29 | 2,000 | 1,991.64 |
| 2026-10-23 | MSCI World (unchanged) | −0.54 | −0.54 | −0.37 | 2,924.38 | 3,000 | 2,980.96 |
| 2026-10-30 | MSCI World (unchanged) | −0.12 | −0.12 | −0.46 | 3,851.32 | 4,000 | 3,977.41 |
| 2026-11-06 | MSCI World (unchanged) | −1.83 | −1.83 | −2.10 | 4,634.69 | 5,000 | 4,904.72 |
| 2026-11-13 | MSCI World (unchanged) | +2.45 | +2.45 | +2.46 | 5,791.95 | 6,000 | 6,025.11 |
| 2026-11-20 | MSCI World (unchanged) | −5.92 | −5.92 | −5.81 | 6,413.82 | 7,000 | 6,679.83 |
| 2026-11-27 | MSCI World (unchanged) | +3.65 | +3.65 | +3.62 | 7,634.96 | 8,000 | 7,899.57 |
| 2026-12-04 | MSCI World (unchanged) | +1.95 | +1.95 | +1.55 | 8,838.48 | 9,000 | 9,065.63 |
| 2026-12-11 | MSCI World (unchanged) | −2.35 | −2.35 | −2.29 | 9,513.00 | 10,000 | 9,852.76 |
| 2026-12-18 | MSCI World (unchanged; roll on fallback data, meter 44 to be redone) | +2.72 | +2.72 | +3.41 | 10,729.54 | 11,000 | 11,120.80 |

Weekly % are next-week returns of the euro ETFs, Friday close to Friday close, from research_data/etf_daily.csv (EUNL 131.64 → 130.54 → 129.84 → 129.685 → 127.315 → 130.44 → 122.715 → 127.20 → 129.68 → 126.635 → 130.08; SXR8 751.32 → 740.78 → 738.04 → 734.62 → 719.16 → 736.84 → 694.06 → 719.18 → 730.32 → 713.62 → 737.92; Yahoo revised 27 Nov EUNL 127.01 → 127.20 and SXR8 717.94 → 719.18 after the early roll). Each row's 1w % is the week that ENDED on that date.
Since live start (10 weeks of returns): pick (MSCI World) −1.19%, S&P 500 ETF −1.78%; pick vs MSCI World 0.0 points (the pick has been MSCI World every week), +0.59 points vs the S&P 500 ETF.

## Plan vs benchmarks (live_vs_sp500: weekly amount into the pick, 0.2% per buy)
- Put in €800 → plan €814.06 (+1.76%), S&P 500 ETF €815.85 (+1.98%): plan −€1.79. (18 Dec amount €60; meter +44 from a fallback roll, FRED Sahm would give about +56.)
- Caveat: the 20 Nov week counts €200, but the site published €100 that week; the 28 Nov roll recomputed it from revised closes. Fixed for future weeks on 5 Dec (published pick/amount/meter frozen); the old row stays as is (history files are never rewritten).

## Demo (EUR 1,000 a week)
- €10,729.54 vs €11,000 deposited vs €11,120.80 in MSCI World: −€391.26 (was −€339.76). 18 Dec trades: no sales; topped up EUNL, Viatris, Nippon Express, Bandai Namco.

## Free Money (% of a one-off stake since 9 Oct, after 0.2% per trade)
| Line | Since 9 Oct | Last week |
|---|---|---|
| Keepers (A, official since 19 Nov) | −36.63% | about +3.5% |
| Keepers + trend guard (B) | −36.63% (guard off, same as A) | about +3.5% |
| Weekly long/short (previous; official until 19 Nov) | −11.37% (long −28.38%, short +5.28%) | −0.57% (long +4.14%, short −5.29%) |
| The rule (index pick) | −1.38% | +2.72% |
| S&P 500 | −1.98% | +3.41% |
Week to 18 Dec: A and B still hold Recruit (−13.5% since 30 Oct), APA (−23.7%, close to the −25% sell line from its peak) and Targa (−3.0%). This week's long/short longs include Palo Alto Networks and Okta. Ten weeks: noise, no conclusions.

## Alert rule
If the pick trails MSCI World by more than 5 points over 26 live weeks, put it first in the report and investigate.
