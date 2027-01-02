# Backlog
Re-rank every run. Format: [priority] title — benefit / effort / notes. Move done items to CHANGELOG.md.

## Fixes and small wins
- [P2] Markets EUR/USD now tops up from ECB; Brent (FRED DCOILBRENTEU, EIA) also lags ~3 days. Consider a Yahoo BZ=F top-up like ^GSPC — freshness / tiny.
- [P3] Good Friday 26 Mar 2027 (Easter Monday 29 Mar): confirm the roll decides on Thursday 25 Mar (check decided_on and that free_money_live's row has Keepers values) — reliability / tiny.
- [P2] Keyless second source for NFCI and the Sahm rule that is actually current (Chicago Fed csv and DBnomics BLS were stale on 19 Dec). Candidate: ALFRED/FRED mirrors only; check last dates before trusting — reliability / medium.
- [P1] Owner decision: the 08:57 UTC 'IndexPilot weekly pick' task has messaged stale data four times (5, 12, 19, 26 Dec). Proposed fix (needs the owner, it is that task's prompt): its STEP 1 dispatches the weekly roll by REST when weekly_now.decided_on is not the latest Friday and waits for it to finish. Until then this admin run dispatches it — reliability / tiny.
- [P1] Owner decision: weekly_history's 20 Nov row says €100→€200 (published €100; rewritten by the 28 Nov roll before rows were frozen). live_vs_sp500 counts €200. Restoring it would rewrite a history file, so only on the owner's say-so — correctness / tiny.
- [P2] Stock P/E etc. now come from annual 10-K figures (up to a year old). If a free quarterly/TTM source appears (SEC companyfacts is keyless but needs a User-Agent and ~500 requests), consider it — accuracy / medium.
- [P3] earnings_next.json is not in the 'IndexPilot weekly pick' task's download list, so only this admin run syncs it to the dashboard. Add it to that prompt if the owner wants it synced at 08:57 too — reliability / tiny.
- [P3] Check a weekly run log for 'FX fallback: TWD from FRED' only if Yahoo misses EURTWD=X; the code path is untested live (FRED blocked from this sandbox) — reliability / small.
- [P3] Page size: dashboard document 244.9 KB of 256 KiB (12 Dec moved demo rules + 'Why US data?' to method.json). Next candidates via data-mhtml: the history intro/warnbox paragraphs, the 10/20/30% plans notes — reliability / small.
- [P3] Headline filter: skim news_feed monthly for new noise patterns (26 Dec added advice columns, celebrity homes, market-cap/forecast pages; next skim late Jan). Stock-pick Google News queries also return product press releases (Bandai games, Gundam): consider adding 'stock OR shares' to the query — quality / tiny.
- [P3] Hourly-bar fallback closes differed from Yahoo's official Friday close by ~0.1% (16 Oct EUNL 130.445 vs 130.54); the Sunday retry fixes the data. Consider deciding only on daily bars and letting Sunday retry instead — correctness / small.
- [P3] Demo page "Why this mix" table: show when each worst fall happened (e.g. −50% (2007–09)); needs the dates in hist_overlay from research.py (headers renamed 12 Dec) — clarity / small.
- [P3] sim_growth + sim_buying are ~300 KB together; if page load gets slow, thin them to every 2nd week before 2020 — speed / small.


## Watch (live record, no tuning)
- [R0e] Keepers A/B: −38.9% in 4 weeks (HPE, DELL, FTNT, then Recruit, APA, Targa all fell hard). 3-stock momentum is very concentrated; at the 26-week review, compare with the 1991 stand-in's worst 3-week spells before judging.
- [R0b] Combinations suggest the demo's 30% stock share is low (best 40–90% with the guard). Re-check with the live record before proposing a demo change; needs owner approval.
- [R0f] (earnings_next.json exists from 21 Nov; consider storing a results_week flag per extra_ledger/Keepers trade going forward so the 26-week review can count it.) Weekly long/short short side: AppLovin short lost 55.8% in its results week (4 Nov). Weakest-momentum shorts are exposed to earnings squeezes; at the 26-week review count how much of the short-side loss came from results weeks (no free earnings calendar yet).
- [R0] After ~26 live weeks compare Keepers (A, official since 19 Nov) vs B (guard) vs the previous long/short; if B leads and the 1991 stand-in agrees, propose B (pull request). Next strategy change: not before Q1 2027.
- [R0d] Signal (0–1) = 0.5 timing + 0.5 own trend (untested part). After ~13 live weeks check whether it predicts next-week returns of the picks.
- [R0c] After ~13 live weeks: do higher stock scores or the 'very jumpy' flag predict next-week returns of the picks?

## Research questions (first Saturday of the month; log in EXPERIMENTS.csv before running)
- [R8] (Next: 2027-02-06.) Index pick: 52-week score with a 1-month skip (12-1, as in stock momentum) vs the current 52-week; testable on ETF weekly and regional monthly data (no downloads); pre-register before running — return / small.
- [R3] Stock score variants (12-1 vs 6-1 momentum, adding low volatility): postponed 5 Dec. French has no 6-1 sorts; low-vol only as US variance deciles from 1963 (50/50 blend with the top momentum decile is the testable proxy; needs a research.py download).
- [R4] Demo stock count: 3 vs 5 stocks. French deciles cannot test it (portfolios, not stocks); needs stock-level history (survivorship-biased if only current S&P 500 members): low priority.
- [R5] Weekly amount tiers vs flat amount on 1927+ US data (2012–today: 13.2% vs 13.1% IRR, no real edge).
