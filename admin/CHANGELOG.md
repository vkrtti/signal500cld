# Changelog (newest first)

## 2027-01-02
- Health: all runs this week succeeded and the weekday crons fired (02:49–04:20 UTC). The Friday cron (Sat 02:49 UTC) did the roll for the holiday week: decided Thu 31 Dec (Xetra closed 31 Dec and 1 Jan, so the Xetra ETFs use 30 Dec; IEMA.AS traded 31 Dec), MSCI World unchanged (score 1.56 vs S&P 500 1.55), €60, meter +61; free_money_live has Keepers values (−35.06%); no NaN; no fallbacks. Pre-live weekly_history meters moved in 6 rows because the Chicago Fed revised NFCI history (normal). The 08:57 weekly-pick task synced fresh data this week; only earnings_next was behind. Closes backlog P1 (holiday week).
- Research (first Saturday, R7, pre-registered E021/E022): a drawdown stop on the US top-10% momentum stand-in (to T-bills after a month-end close 25%/15% below peak, back above the 10-month average). 1927–2026: no stop 16.7%/yr Sharpe 0.66 worst fall −75.8%; 25% stop 16.4%/0.68/−50.9%; 15% stop 15.5%/0.67/−46.5%. Recent half 1977–today: 16.9% vs 16.2% and 14.9%. Both rejected (fail return); non-US test not needed. Idea retired (failed twice). Numbers in free_money_proxy_stats (new rows + Sharpe and halves on every row), Method text; script tools/research/r7_stop.py. 22 variants tried.
- Data: markets EUR/USD was a week old (FRED H.10 lag); update.py now tops DEXUSEU up with the ECB euro reference rate (keyless; eurofxref-hist-90d.xml): 1.0585 on 31 Dec (was 24 Dec 1.0711). Method data table and PLAYBOOK list it.
- Text fixes: Your plan said 'the close of Thursday 31 Dec' although the Xetra ETFs' last close was 30 Dec; now 'the week's last closing prices (up to …; on exchange holidays the day before)'. The AI bot no longer claims the decision is 'redone every Saturday 06:00 UTC'.
- Dashboard: synced earnings_next, free_money_proxy_stats, markets, news_feed, method and the page (244.9 KB of 256 KiB).

## 2026-12-26
- Health: all runs this week succeeded and the weekday crons fired (02:30–03:27 UTC). The 22 Dec run redid the 18 Dec fallback roll on FRED data (last_roll fallbacks {}, meter +56; research_data/fred/ filled), closing backlog P1. But the weekly roll failed (annotation on a green run): Friday 25 Dec is a Xetra holiday, and the roll waited for Friday closes until Sunday. The 08:57 weekly-pick task therefore synced and messaged last week's decision (fourth time).
- Fix (indexpilot.py, update.yml): xetra_holiday() (1 Jan, Good Friday, Easter Monday, 1 May, 24–26 and 31 Dec); a holiday Friday is decided at once on the week's last session; the workflow counts any decision inside the week as that week's roll (else weekend crons would redo it). Your plan dates follow week_of. Roll dispatched 10:50 UTC: decided Thu 24 Dec, MSCI World unchanged (score 1.40 vs S&P 500 1.36), €60, meter +61; only the new weekly_history row changed; no NaN.
- Bug exposed by that roll and fixed: free_money_live looked up the keepers and the long/short ledger by the Friday label, so the holiday week had Keepers A/B = null. Lookups now go through the session date; rerun filled it (Keepers −35.14%).
- Headlines (backlog P3): news.py drops personal-finance advice columns (Moneyist, 'my bank account', 'Is it fair to…'), celebrity property stories, market-cap and price-forecast pages and product 'official site' pages (8 of 64 titles, two were the Overview's top headlines).
- Method: the weekly routine explains holiday Fridays.

## 2026-12-19
- Health: FRED (Federal Reserve data) was down all day. The Friday cron (fired Sat 01:31 UTC) tried the roll, waited 26 min on FRED and skipped it; the 08:57 weekly-pick task then synced and messaged last week's data (third time). No gauges or markets had updated since 18 Dec.
- Fix (update.py): FRED circuit breaker and a second pass; Yahoo (yfinance) fallback for market series (S&P 500, VIX, indexes, EUR/USD, Brent, bitcoin), marked on the Markets page; our own FRED copy of the roll's series in research_data/fred/ (filled on the next weekly run with FRED up); the roll only uses FRED (or our copy) for NFCI, Sahm and the yield curve; research_data/last_roll.json records fallbacks and scheduled weekend and weekday runs redo a roll that used any. Error annotations now name the missing series.
- Mistake caught: a first fallback version used the Chicago Fed NFCI csv (stopped 24 Apr 2026), a DBnomics copy of BLS unemployment (stopped Jan 2025) and ^TNX−^IRX for the curve. The roll it produced (decided 18 Dec: MSCI World unchanged, score 1.36 vs S&P 500 1.34, €60) has the right pick and amount, but meter +44 uses a wrong Sahm 0.37 (FRED −0.03; about +56 with it) and ~100 pre-live backtest rows in weekly_history differ. Published live rows untouched. It is redone automatically on the first run with FRED back (same Friday, demo/Free Money restart from 'prev'). Gauge rows NFCI/Sahm/unemployment/CPI restored to their last FRED values.
- Fixed: unrounded Yahoo VIX in the status bar (17.389999389648438): Yahoo closes rounded, weekly_now macro fields rounded.
- Headlines: filter drops tokenized-stock pages, stock forums, call transcripts, GF Score / generic 'Stock Analysis' blurbs, 'underperforms <day> when compared to competitors' and Fed staff enforcement notices (9 items in this week's feed).

## 2026-12-12
- Health: no weekly roll had run by 10:47 UTC. GitHub's scheduler is now ~13 h late (Thursday's 22:30 UTC cron started Fri 11:42; Friday's had not started; the Saturday 06:17/09:47 crons had not fired). The 08:57 weekly-pick task therefore synced and messaged last week's data (second time after 5 Dec). Weekly roll dispatched 10:47 UTC: decided 11 Dec, MSCI World unchanged (score 1.19, S&P 500 1.12), €60, meter +25; no error annotations, no NaN, only the new weekly_history row changed; Friday closes present (EUNL 126.635, SXR8 713.62). Kenneth French data now runs to Oct 2026 (French revised past months by up to 1 point; normal).
- Checked: Keepers A keeps APA at 75.7% of its peak (sell line 75%); state peak = entry for all three, consistent with weekly closes.
- Dashboard: 44 datasets synced (the whole roll, plus plans_growth/plans_summary/plans_years, changed 14 Nov and never synced), then method and the page.
- Page size (backlog P2): demo 'The rules' cards and the 'Why US data?' box moved to method.json (data-mhtml). Dashboard document 246.4 → 244.9 KB of 256 KiB. Demo table headers now say 'Worst fall from peak' (backlog P3, part).

## 2026-12-05
- Health: the early-Saturday run (03:44 UTC) was green but its weekly roll failed (annotation: KeyError on Price/Market Cap/52 Week High/Low): datasets/s-and-p-500-companies-financials switched to SEC 10-K fields this week. Nothing was overwritten, but the 08:57 weekly-pick task ran on last week's data.
- Fix: sp500_rank rebuilds price, 52-week range, P/E, P/S, P/B from our own closes cut at the decision Friday and the new 10-K fields; a broken fundamentals file now falls back to price-only ranking instead of stopping the roll. Weekly roll dispatched 10:49 UTC: decided 4 Dec, MSCI World unchanged, €60, meter +54, no NaN. Method data table explains the new source.
- Bug: each roll recomputed the previous live week's amount and meter from Yahoo's revised closes (20 Nov: published €100, rewritten to €200 on 28 Nov). Published pick/amount/meter are now frozen; the old row is left for the owner to decide. Tied stock scores now sort deterministically (rerun swapped TRGP/MRNA order).
- Research (first Saturday, R2, pre-registered E019/E020): buffer 0.15 → ETF 14.3%/yr Sharpe 0.87, regional 9.3%/0.59; 0.35 → 15.2%/0.92 and 9.7%/0.60; current 0.25 → 16.4%/0.98 and 9.6%/0.61. Both rejected. 0.25 peaks on the ETF set it was chosen on but not on regional data, so part of the ETF edge depends on that setting (Method says so). Variants in ip_variants / hist_rotation_variants; script tools/research/r2_buffer.py; 20 rows in EXPERIMENTS.csv. R3 postponed (no free 6-1 data).
- Headlines: news.py also drops quote/holder pages, auto 'outperforms market' blurbs, price-target and first-person columns (5 of 62 titles).

## 2026-11-28
- Health: Friday's scheduled run (04:06 UTC Sat) did the weekly roll for 27 Nov (MSCI World unchanged, €60, meter +29); all runs this week succeeded, no error annotations, no NaN, markets dated 27 Nov. The 08:57 weekly-pick task had synced every changed data file (diff per dataset + one blob cmp); only earnings_next (not in its list) was behind.
- Verified (backlog P2): last week's late Saturday/Sunday crons (21 Nov 14:41 and 16:58, 22 Nov 14:41 UTC) logged daily updates only (news, markets, earnings, meta) and did not touch demo_ledger or pick_rank.
- Headlines: news.py's noise filter now also drops first-person reader-letter columns ("I hate that…", "Am I a hypocrite?", "will I lose money", "my 401(k)", "Who's to blame?") and quote pages ("Stock Quote Price and Forecast"); 4 of 60 current titles matched, no market news.
- Page size (backlog P2): Index pick 'rule updated' note, 'What it does well / What to doubt' cards and the Free Money timing/trend explanation moved to method.json rows (data-mhtml; numbers still bound with data-source). Dashboard document 249.1 → 246.4 KB of 256 KiB.
- Data check: Yahoo revised the 20 Nov closes after the early roll (EUNL 122.965 → 122.715); this week's roll picked up the revision in etf_daily.csv, LIVE.md uses it.
- Dashboard: synced earnings_next, method and the page.

## 2026-11-21
- Health: Friday's scheduled run (03:22 UTC Sat) did the weekly roll for 20 Nov; all data fresh, no NaN; the Saturday 06:17/09:47 crons had not fired by 10:50 UTC (known GitHub behaviour). The 08:57 weekly-pick task had already synced every changed file (checked: diff per dataset + one blob cmp).
- Data: new docs/data/earnings_next.json (scripts/earnings.py, every run, keyless Yahoo calendars via yfinance; failed tickers keep a still-future previous date). Stock chips show 'results 26 Nov' when a held stock reports within 14 days (prices often jump on results days; R0f: AppLovin short −55.8% in its results week). Added to runtime DATASETS, meta, Method data table and a new dashboard dataset doc. Daily run dispatched: all 12 tickers got a date on the runner (Naspers NPN.JO, a long/short short, reports 25 Nov). Dashboard: page (249.1 KB of 256 KiB), method, news_feed and the new earnings_next dataset synced.
- Backlog P2 meter check done: weeks per label since 2012 are spread (weak 109, mixed 113, strong 326, very strong 229); no cut-off change.

## 2026-11-19 (later): Keepers is the official Free Money strategy (owner approved)
- Owner approved in chat; applied on main without a pull request at the owner's request (this quarter's second strategy change; the owner overrode the one-per-quarter rule).
- Before → after: official Free Money = weekly long/short (3 long + 3 short, all closed every Friday, ~0.4%/week costs; stand-in since 1991 3.9%/yr) → Keepers (A) (3 long, keep while in the top 20%, sell on drop-out or −25% from peak; stand-in since 1991 15.6%/yr, 1927–2026 16.8% vs 5.9%). Live after 5 weeks (not used to decide): Keepers −33.4%, long/short −14.9%.
- Site: Overview card shows the Keepers (Buy/Keep/Sell); Free Money tab puts Keepers first ("official · A"), the long/short last ("previous", still tracked); chart and legend labels, trading notes, FAQ, Method, AI-bot answer and the Simulation note updated. Your plan already used Keepers. No data file or history changed; the pipeline still tracks all three.
- Scheduled task "IndexPilot weekly pick" prompt updated: Keepers listed first as official, long/short only in the live comparison.
- Scheduled task "IndexPilot admin" prompt updated (owner approved): step 5 and the report compare Keepers (A, official) vs B vs the previous long/short; the approval list no longer mentions making Keepers official.

## 2026-11-19 (owner's request: full UI/UX, strategy and indicator review)
- Bug: the per-stock "signal" read ~0.51 on nearly every pick. It averaged one market-wide timing number (0.03) with sigmoid(2 × momentum% ÷ volatility%), which is ~1.0 for any top-momentum stock. Replaced by "trend" (0–1): percentile of 12-1 month return ÷ volatility among all stocks of the index (pipeline field trend_q in pick_rank; page falls back to ranking the listed stocks). Market timing is shown separately (monthly, with its data month). Shorts' trend chips are red. FAQ and Method text updated.
- Market meter: VIX and distance from the record were contrarian (+ when falling/fearful) while the label said "strong market"; all six parts now score + for a calm, rising market (VIX: clip((20 − VIX)/10); record: clip(1 + drawdown/10%)). Descriptive only, no rule uses it; meter_test recomputes.
- Research E017 (pre-registered): two best indexes 50/50. ETF 14.2%/yr Sharpe 0.92 vs 16.5%/0.99; regional 11.0%/0.71 vs 9.8%/0.62 but 2009–today half 10.5 vs 10.7. Rejected (data sets disagree). In ip_variants/hist_rotation_variants as key top2; Method updated. 17 variants tried.
- UI: phone tables show only key columns (index, demo holdings, stocks, ledger, simulation, meter); ETF badges WLD/US/NDX/EU/JP/EM and company initials for number tickers; live plan chart shows gain or loss vs break-even (the value lines overlapped); Your plan folds the optional stocks step away with its live record; Why this plan adds the regional result vs North America; Free Money dates short; combo chart x label no longer overlaps on phones; tier table fits 390px; balanced headings.
- Headlines: news.py drops reader-letter advice columns and quote pages.
- Weekly rerun dispatched to produce trend_q, the new meter and the top2 rows. It exposed a bug: a mid-week rerun valued the demo and Keepers at Wednesday's stock prices and FX under Friday's date (demo 5,792 → 5,702, Keepers −33.4% → −35.1%). Fixed (prices cut at the decision Friday) and rerun again, which restarts from last week's saved state.
- Meter label cut-offs moved to +60/+30/0/−30 (the one-way meter reads higher; 62% of weeks were 'very strong'); meter_test buckets use the same cut-offs. Since 2012 low readings were followed by higher 52-week returns (weak 21%, very strong 9%); the page says so.
- Dashboard: synced the 26 changed data files and the page (247.5 KB of 256 KiB).

## 2026-11-14
- Health: the Friday 22:30 UTC cron fired 02:36 UTC Saturday and did the weekly roll (decided 13 Nov: MSCI World unchanged, €60, meter +38); all runs this week succeeded, no error annotations; no NaN; markets dated 13 Nov. The 08:57 UTC weekly-pick task had already synced every data file (blob = repo file checked), so no dashboard sync was needed beyond this run's changes. Page test NO ERRORS, shots NO PROBLEMS.
- Workflow: the Saturday 06:17/09:47 and Sunday crons fire hours late (7 Nov at 13:05 and 15:56, 8 Nov at 13:35) and each redid the roll after the dashboard sync (rewrote demo_ledger rank notes and pick_rank). Scheduled weekend runs now only roll when weekly_now.decided_on is not yet the latest Friday; otherwise they do the daily update. Manual weekly=true dispatches always roll.
- Bug: free_money_variants_state nested a full copy of itself in 'prev' every week (5 levels, 9.8 KB and growing quadratically). 'prev' now keeps one level only; the existing file is not edited by hand and shrinks at the next roll.
- Checked: Moderna's +800% 1-year move (rank 35, note "verify") is real (news: $263 high after its results). S&P 500 member list still current (503 rows incl. APP, HOOD, DDOG).

## 2026-11-07
- Health: the Friday 22:30 UTC cron fired at 02:12 UTC Saturday and did the weekly roll (decided 6 Nov, MSCI World unchanged, €60, meter +45); the 08:57 UTC weekly-pick task then synced this week's files (blob = repo file checked). The Saturday 06:17/09:47 crons again did not fire. No NaN values; daily data dated 6 Nov.
- Research R1 (first Saturday): deciding less often, pre-registered as E015/E016. ETF 2012–today: last Friday of the month only 15.5%/yr, Sharpe 0.93 vs weekly 16.3%, 0.98 (halves 12.3/18.5 vs 13.9/18.5), switches 1.3 vs 1.4 a year. Regional 1991–today, quarterly vs monthly: 9.9% vs 9.8%, Sharpe 0.62 both, 2009–today half worse (10.2 vs 10.7). Rejected; the weekly check stays. Variants are now part of the pipeline (ip_variants riskadj_monthly, hist_rotation_variants pick_quarterly) and the result is on the Method page with numbers bound to those files. Script: tools/research/r1_decision_frequency.py.
- Weekly rerun dispatched (10:55 UTC) to produce the new variant rows; Yahoo had revised the 6 Nov closes (EUNL 127.24 → 127.315), so the demo, live and Free Money figures moved slightly (same-day rerun from 'prev').
- FX: Taiwan dollar fallback from FRED DEXTAUS × DEXUSEU when Yahoo has no EURTWD=X (ECB does not publish TWD). Method and PLAYBOOK updated.
- Page: 10/20/30% plans intro and risk prose moved to method.json rows (injected via data-mhtml), dashboard document 246.3 → ~243.7 KB. Index pick page: the rule-change note no longer says EM was picked "this week".
- Checked: the AppLovin short's −55.8% week (228.50 → 356.10) matches news of a 20%+ jump on its 4 Nov results.
- Dashboard: re-synced every file the rerun changed, plus method and the page.

## 2026-10-31
- Weekly roll: neither Saturday cron had fired by 10:48 UTC (the 09:47 one fired at 11:04 last week); dispatched by hand, succeeded, decided on Friday 30 Oct (pick MSCI World unchanged, €60, meter +39). Friday closes present, no NaN.
- Workflow: the Friday 22:30 UTC cron always fires ~01:45 UTC Saturday (after Friday's close), so a scheduled run on a Saturday/Sunday (UTC) now does the weekly roll. The roll should exist before the 07:57 UTC "IndexPilot weekly pick" task; a missing Friday close still stops the roll and a later run retries.
- FX: ECB euro reference rates (keyless) as fallback when a Yahoo exchange rate is missing (Method and PLAYBOOK updated).
- Page: the research sub-tab header + "Why US data?" note was repeated on three pages; now one template cloned at load (−1.6 KB on the 256 KiB dashboard document).
- Checked: markets.json S&P 500 dated the latest session (30 Oct); stock universe has only current S&P 500 members (NU, PDD are from the emerging-market list).
- Dashboard: synced every data file changed since the weekly-pick task's 09:00 UTC sync (it ran before the roll again) plus the page.

## 2026-10-24
- Weekly roll: the Saturday 06:17 UTC scheduled run had not fired by 09:48 UTC; dispatched by hand, succeeded, decided on Friday 23 Oct (pick MSCI World unchanged, €60). Added a second Saturday cron at 09:47 UTC.
- S&P 500 member list: the stock universe now comes from the current constituents file; the fundamentals file (which still listed PARA, WBD, HES, ANSS, K and ~40 other former members, and missed ~44 new ones such as APP, HOOD, DDOG) is only used for current members. Tested on today's files: 503 members, 457 with fundamentals, no PARA/WBD.
- Markets: FRED's SP500 lagged (last value 21 Oct on 24 Oct); update.py now tops it up with Yahoo ^GSPC closes for finished sessions after FRED's last date (keyless). Method data table updated.
- Checked: the one-time rule-change note is gone from the Overview (rule_change_from null).
- Dashboard: synced the 25 data files changed since each dataset's last sync (the 07:57 UTC weekly-pick task had synced before the roll).

## 2026-10-17
- Weekly roll: the Saturday 06:00 UTC scheduled run never fired; dispatched by hand. Yahoo's bulk download returned an empty Friday row for all six euro ETFs, so the first roll decided on Thursday's close and the demo wrote NaN (cash, benchmark, IEMA sale). Fixes: empty rows dropped, per-ticker fallback (daily, then hourly bars) for missing latest sessions, the Saturday roll stops (Sunday retry) if Friday is still missing, NaN-safe demo prices, and the data writer never writes NaN (null + warning).
- Demo files (demo_state, demo_ledger, demo_value) restored to the last good version (9 Oct, committed by the bot at 00:42 UTC) to undo the NaN write, then the week was rerun on Friday's close. No valid row changed. Demo reruns on the same day now restart from a saved 'prev' state (tested: second rerun left the ledger identical).
- Stock ranking skips stale/reused tickers (USD price under 1 or −95% in a year). PARA (Paramount became PSKY in 2025; Yahoo still quotes PARA at 0.54) had been shorted 9–16 Oct (+18%, stays in extra_ledger); this week's short is BSX instead.
- Demo core switched from MSCI Emerging Markets (IEMA, −5.6%) to MSCI World at this roll as the rule says; demo_value rows gain core_etf.
- Workflow: weekly crons at 06:17 UTC (off the hour), runner pinned to ubuntu-24.04 (ubuntu-latest moves to 26 on 19 Oct), checkout v5 / setup-python v6.
- Live charts with few weeks tick on data dates (were hourly ticks); last x label no longer clipped. 'Extra profit' renamed Free Money :D everywhere left (bot answers, Method, dataset titles).
- Checked: Free Money A −19.53% matches a hand calculation from the holdings; Overview and Free Money live charts draw from week 2.

## 2026-10-14
- Signal 0–1 on every stock: half market timing (research.py timing(): expanding-window model 1937–today, no look-ahead; 0–0.2 band: +13.4% avg next year, 29% losing years; 0.8–1: +22.7%, 15%), half own trend. Timing card on Free Money, timing line in Your plan. First reading 0.03 (end Aug 2026).
- Stock lists (Your plan, Overview, Free Money) show each stock's rank as 'stronger than X%' (shorts: 'weaker than X%') plus 'very jumpy' (volatility > 60%) and 'trend guard on' tags; FAQ entry explains them.

## 2026-10-13
- Three main tabs (Overview, Your plan, FAQ), the rest under More. New 'Your plan' page: buy amount + ISIN + when, what to sell (nothing unless the list says so), optional Keepers stocks with Buy/Keep/Sell, next check date. Method text moved to docs/data/method.json (page −21 KB). free_money_holdings gains an action field.
- Simulation: Combinations section (the index pick + 0–100% in a stock strategy, 1991–today, both halves): best return per risk was the rule + 70% Keepers with guard (13.3%/yr, worst year −18.1%, Sharpe 0.72 vs 0.48 for the rule alone), but the best share differs by half (90% vs 40%). Live 70/30 mixes shown from 16 Oct. Page slimmed (dead code, shorter AI guide); tools/dash_page.py also minifies CSS.
- Free Money: two long-only paper versions tracked live from 9 Oct (A Keepers, B Keepers + trend guard; state in free_money_variants_state.json, holdings in free_money_holdings.json), all live lines now after 0.2% per trade, stand-in adds long + trend guard (14.2%/yr since 1991). Tab rebuilt: 3 strategy cards, one live chart, one history chart, details folded away.
- Free Money: long-only and short-only lines in the live chart and the 1991 stand-in (stand-in: long 15.4%/yr, short −12.4%/yr, both 3.7%/yr; before costs). Index pick details: removed the growth chart and backtest tables that duplicated Simulation (page size).
- FAQ tab: 14 short answers from docs/data/faq.json with live numbers. Fixed direct links to the new tabs drawing nothing. Active tab stays visible on phones.
- Extra profit renamed "Free Money :D" (owner's request) and moved to the main tabs: live record vs the rule and the S&P 500 since 9 Oct, plus a stand-in simulation since 1991 (US momentum long/short: 3.7%/yr vs rule 9.8% and North America 11.0%; worst year −43.7% in 2009).
- Redesign for simplicity: Overview / Simulation / History / Method + More menu; live plan-vs-S&P 500 chart on the Overview; all strategies in one Simulation chart; History compares the rule with the S&P 500 (ETFs 2012–today, regions 1991–today). New data files listed in PLAYBOOK. Unfinished-week guard in the engine.
- Scheduled task "IndexPilot admin" created (Saturdays 12:47 Helsinki).
- Daily data update dispatched by hand: the 22:30 UTC scheduled run had not fired (no scheduled run has fired yet). Run succeeded; page test clean.
- PLAYBOOK: workflow dispatch must use the REST API (GraphQL is blocked).

## 2026-10-12
- Admin setup: admin/ memory folder, page/body.html as the page source, tools/build_site.py, tools/test/page_test.js, tools/shots.py.
- Overview explains once that the new rule replaced this week's earlier pick (MSCI Emerging Markets → MSCI World).

## 2026-10-11
- Index pick rule changed to return per unit of risk (52-week return ÷ volatility, 0.25 buffer); see EXPERIMENTS E002. Live from 2026-10-09.
- Signal meter renamed market meter; labels made descriptive because it has no predictive value (E008).
- Overview 3-step to-do; stale-data banner; rule-variant tables on the Index pick page; AI bot intents extended.
- Reliability: Sunday retry run, failed sources keep last data, weekly roll failure no longer breaks the job.
- Removed the remaining S&P 500 plan text and data files.
- Demo account: EUR 1,000 deposited weekly; 70% index ETF + 30% top 3 stocks; opened 2026-10-09.
