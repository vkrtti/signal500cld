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
| 2026-12-18 | MSCI World (unchanged; redone on FRED data 22 Dec, meter +56) | +2.72 | +2.72 | +3.41 | 10,729.54 | 11,000 | 11,120.80 |
| 2026-12-24 (Thu; Fri 25 Dec exchange holiday) | MSCI World (unchanged) | +0.89 | +0.89 | +0.65 | 11,828.79 | 12,000 | 12,219.97 |
| 2026-12-31 (Thu; Xetra closed 31 Dec and 1 Jan, so Xetra ETFs use 30 Dec) | MSCI World (unchanged; score 1.56 vs S&P 500 1.55) | +1.63 | +1.63 | +1.78 | 12,958.97 | 13,000 | 13,419.69 |

Weekly % are next-week returns of the euro ETFs, Friday close to Friday close, from research_data/etf_daily.csv (EUNL 131.64 → 130.54 → 129.84 → 129.685 → 127.315 → 130.44 → 122.715 → 127.20 → 129.68 → 126.635 → 130.08 → 131.24 (23 Dec, Xetra's last session of the week) → 133.385 (30 Dec); SXR8 751.32 → 740.78 → 738.04 → 734.62 → 719.16 → 736.84 → 694.06 → 719.18 → 730.32 → 713.62 → 737.92 → 742.70 → 755.94; Yahoo revised 27 Nov EUNL 127.01 → 127.20 and SXR8 717.94 → 719.18 after the early roll). Each row's 1w % is the week that ENDED on that date.
Since live start (12 weeks of returns): pick (MSCI World) +1.33%, S&P 500 ETF +0.61%; pick vs MSCI World 0.0 points (the pick has been MSCI World every week), +0.72 points vs the S&P 500 ETF.

## Plan vs benchmarks (live_vs_sp500: weekly amount into the pick, 0.2% per buy)
- Put in €920 → plan €955.48 (+3.86%), S&P 500 ETF €956.60 (+3.98%): plan −€1.12. (31 Dec amount €60, meter +61 'very strong'.)
- Caveat: the 20 Nov week counts €200, but the site published €100 that week; the 28 Nov roll recomputed it from revised closes. Fixed for future weeks on 5 Dec (published pick/amount/meter frozen); the old row stays as is (history files are never rewritten).

## Demo (EUR 1,000 a week)
- €12,958.97 vs €13,000 deposited vs €13,419.69 in MSCI World: −€460.72 (was −€391.18; the stocks lagged). 31 Dec trades: no sales; topped up EUNL, Viatris, Nippon Express, Bandai Namco.

## Free Money (% of a one-off stake since 9 Oct, after 0.2% per trade)
| Line | Since 9 Oct | Last week |
|---|---|---|
| Keepers (A, official since 19 Nov) | −35.06% | about +0.1% |
| Keepers + trend guard (B) | −35.06% (guard off, same as A) | about +0.1% |
| Weekly long/short (previous; official until 19 Nov) | −8.84% (long −22.94%, short +3.38%) | +3.77% (long +4.83%, short +2.72%) |
| The rule (index pick) | +1.12% | +1.63% |
| S&P 500 | +0.41% | +1.78% |
Week to 31 Dec: A and B still hold Recruit (−13.3% since 30 Oct), APA (−19.3%) and Targa (−1.2%). This week's long/short: long BayCurrent, Fortinet, Palo Alto Networks; short Baidu, Fair Isaac, Fidelity National Information Services. Twelve weeks: noise, no conclusions.

## Alert rule
If the pick trails MSCI World by more than 5 points over 26 live weeks, put it first in the report and investigate.
