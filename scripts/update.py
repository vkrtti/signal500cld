"""IndexPilot data update. Run by GitHub Actions (see .github/workflows/update.yml).

Daily (every run): refreshes the market gauges (VIX, yield curve, Sahm rule, credit) and the markets table
from the Federal Reserve (FRED), plus the S&P 500 company list used for the US stock universe.
Weekly (--weekly, the Saturday run): also picks the main index, sets next week's buy amount and the
market meter, ranks the picked index's stocks and rolls the demo account (via indexpilot.py).

Usage: python scripts/update.py [--weekly] [--data docs/data] [--offline DIR]
--offline DIR reads <SERIES>.csv / fin.csv / cons.csv from DIR instead of the internet (for testing).
A source that fails keeps its previous data; the run never deletes data.
"""
import argparse, datetime as dt, io, json, os, subprocess, sys, time, urllib.request
import numpy as np, pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument('--weekly', action='store_true')
ap.add_argument('--data', default='docs/data')
ap.add_argument('--offline')
ap.add_argument('--research', default='research_data')
args = ap.parse_args()
D = args.data
NOW = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
UA = {'User-Agent': 'Mozilla/5.0 (IndexPilot data updater; +https://github.com)'}
log = lambda *a: print('[update]', *a, flush=True)

def load(name, default=None):
    p = os.path.join(D, name + '.json')
    return json.load(open(p)) if os.path.exists(p) else default

def _clean(o, path, bad):
    if isinstance(o, float) and (o != o or o in (float('inf'), float('-inf'))): bad.append(path); return None
    if isinstance(o, dict): return {k: _clean(v, f'{path}.{k}', bad) for k, v in o.items()}
    if isinstance(o, list): return [_clean(v, f'{path}[{i}]', bad) for i, v in enumerate(o)]
    return o

def save(name, obj):
    bad = []; obj = _clean(obj, name, bad)   # NaN is not valid JSON and breaks the page: write null and warn
    if bad: print(f'::warning::{name}: {len(bad)} NaN/inf values written as null (first: {bad[0]})')
    json.dump(obj, open(os.path.join(D, name + '.json'), 'w'), separators=(',', ':'), allow_nan=False)
    meta = load('meta', {})
    if name in meta: meta[name]['updated'] = NOW
    json.dump(meta, open(os.path.join(D, 'meta.json'), 'w'), indent=1)
    log('saved', name)

def get_text(url, offline_name, tries=4, timeout=60):
    if args.offline:
        return open(os.path.join(args.offline, offline_name)).read()
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read().decode('utf-8')
        except Exception as e:
            log(f'fetch failed ({attempt + 1}/{tries}) {url}: {e}')
            if attempt + 1 < tries: time.sleep(5 * (attempt + 1))
    raise RuntimeError('could not fetch ' + url)

LONG = {'VIXCLS': '2010-01-01', 'NFCI': '2010-01-01', 'SAHMREALTIME': '2010-01-01', 'T10Y3M': '2010-01-01', 'NASDAQCOM': '1971-01-01', 'NASDAQ100': '1986-01-01', 'NIKKEI225': '1960-01-01', 'DEXUSEU': '1999-01-01', 'CBBTCUSD': '2014-12-01', 'DCOILBRENTEU': '1987-01-01'}

FRED_DOWN = [0]   # consecutive FRED series that failed every try; after 2, the rest get one short try (19 Dec 2026: FRED hung, runs took 30+ min)

NEED = ['SP500', 'VIXCLS', 'NFCI', 'SAHMREALTIME', 'T10Y3M']   # the weekly roll cannot run without these

def fred(series, start=None):
    start = start or LONG.get(series, '2015-01-01')
    down = FRED_DOWN[0] >= 2 and series not in NEED
    try:
        txt = get_text(f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}&cosd={start}', series + '.csv', tries=1 if down else 3, timeout=20 if down else 45)
    except Exception:
        FRED_DOWN[0] += 1; raise
    FRED_DOWN[0] = 0
    df = pd.read_csv(io.StringIO(txt))
    df.columns = ['date', 'v']
    df['v'] = pd.to_numeric(df.v, errors='coerce')
    df = df.dropna()
    df['date'] = pd.to_datetime(df.date)
    if df.empty: raise RuntimeError('no rows for ' + series)
    return df.set_index('date').v

# ---------------------------------------------------------------- fallbacks when FRED is down (all keyless)
# 1. research_data/fred/<SERIES>.csv: our own copy of the series the weekly roll needs, refreshed on every weekly run.
# 2. Yahoo Finance via yfinance for market series (tops up the copy, or the whole history if there is no copy).
# 3. Chicago Fed's own NFCI file; BLS public API v1 for the unemployment rate (Sahm rule computed from it).
FRED_CACHE = os.path.join(args.research, 'fred')
CACHED = ['SP500', 'VIXCLS', 'NFCI', 'SAHMREALTIME', 'T10Y3M', 'DGS10', 'UNRATE']
YAHOO = {'SP500': '^GSPC', 'VIXCLS': '^VIX', 'DGS10': '^TNX', 'NASDAQCOM': '^IXIC', 'NASDAQ100': '^NDX', 'DJIA': '^DJI',
         'NIKKEI225': '^N225', 'DEXUSEU': 'EURUSD=X', 'DCOILBRENTEU': 'BZ=F', 'CBBTCUSD': 'BTC-USD'}
TODAY = pd.Timestamp(dt.datetime.now(dt.timezone.utc).date())
SOURCE = {}   # series -> where today's values came from, when not FRED

def yahoo(ticker, start):
    import yfinance as yf
    g = yf.download(ticker, start=pd.Timestamp(start).strftime('%Y-%m-%d'), interval='1d', auto_adjust=False, progress=False)['Close']
    g = (g.iloc[:, 0] if isinstance(g, pd.DataFrame) else g).dropna().astype(float).round(4)   # float32 noise: 17.389999389648438
    g.index = pd.to_datetime(g.index).tz_localize(None).normalize()
    return g[g.index < TODAY]   # finished sessions only

def yahoo_series(sid, start):
    pct = lambda s: s / 10 if len(s) and float(s.median()) > 20 else s   # CBOE yield indexes were once quoted x10
    if sid == 'T10Y3M':   # 10-year minus 13-week Treasury yield (^IRX is a bill rate, close to FRED's 3-month yield)
        a, b = pct(yahoo('^TNX', start)), pct(yahoo('^IRX', start))
        return (a - b).dropna().round(2)
    s = yahoo(YAHOO[sid], start)
    return pct(s) if sid == 'DGS10' else s

def cache_load(sid):
    p = os.path.join(FRED_CACHE, sid + '.csv')
    if not os.path.exists(p): return None
    s = pd.read_csv(p, parse_dates=['date']).set_index('date').v.dropna()
    return s if len(s) else None

def fallback(sid):
    # Only market prices come from a second source. NFCI, the Sahm rule and the like have no equal keyless twin:
    # 19 Dec 2026 the Chicago Fed file had stopped at 24 Apr and a Sahm rule computed from BLS data read 0.37 vs FRED's -0.03.
    c = cache_load(sid)
    if sid in YAHOO or sid == 'T10Y3M':
        if c is not None:
            add = yahoo_series(sid, c.index[-1] - pd.Timedelta(days=7))
            add = add[add.index > c.index[-1]]
            SOURCE[sid] = 'our copy + Yahoo' if len(add) else 'our copy'
            return pd.concat([c, add]).sort_index()
        SOURCE[sid] = 'Yahoo'; return yahoo_series(sid, LONG.get(sid, '2015-01-01'))
    if c is not None: SOURCE[sid] = 'our copy'; return c
    raise RuntimeError('no fallback for ' + sid)

# ---------------------------------------------------------------- fetch
S = {}
ALL = ['SP500', 'VIXCLS', 'NFCI', 'SAHMREALTIME', 'T10Y3M', 'BAMLH0A0HYM2', 'DFF', 'DGS10', 'UNRATE', 'CPIAUCSL',
       'NASDAQCOM', 'NASDAQ100', 'DJIA', 'NIKKEI225', 'DEXUSEU', 'DCOILBRENTEU', 'DTWEXBGS', 'CBBTCUSD']
for sid in ALL:
    try: S[sid] = fred(sid); log(sid, 'ok', S[sid].index[-1].date(), S[sid].iloc[-1])
    except Exception as e: log('WARN', sid, e)
# FRED fails intermittently (19 Dec 2026: some series loaded, others timed out): one more pass after a pause for the missing ones
miss = [k for k in ALL if k not in S]
if miss and not args.offline:
    time.sleep(30); FRED_DOWN[0] = 0
    for sid in miss:
        try: S[sid] = fred(sid); log(sid, 'ok on second pass', S[sid].index[-1].date())
        except Exception as e: log('WARN second pass', sid, e)
for sid in ALL:
    if sid in S or args.offline: continue
    try:
        S[sid] = fallback(sid); log(sid, 'fallback', SOURCE.get(sid), S[sid].index[-1].date(), S[sid].iloc[-1])
    except Exception as e2: log('WARN no fallback for', sid, e2); print(f'::warning::{sid}: FRED and fallback failed ({str(e2)[:150]})')
if SOURCE: print('::warning::FRED failed for ' + ', '.join(f'{k} ({v})' for k, v in SOURCE.items()) + '; used keyless fallbacks')
# FRED's SP500 series often lags 1-2 sessions (seen 2026-10-24: last value 21 Oct). Top it up with Yahoo's ^GSPC closes
# (yfinance, keyless) for the days after FRED's last date, so the markets table and the weekly roll use Friday's close.
if 'SP500' in S and 'SP500' not in SOURCE and not args.offline:
    try:
        add = yahoo('^GSPC', S['SP500'].index[-1] - pd.Timedelta(days=7))
        add = add[add.index > S['SP500'].index[-1]]
        if len(add):
            S['SP500'] = pd.concat([S['SP500'], add]).sort_index(); log('SP500 topped up from ^GSPC', [d.date().isoformat() for d in add.index])
    except Exception as e:
        log('WARN ^GSPC top-up', e)
# FRED's DEXUSEU (Federal Reserve H.10) lags about a week. Top it up with the ECB euro reference rate (14:15 CET, free and
# keyless; last 90 days) for the days after FRED's last date. Used for the markets table only (the roll's FX comes from Yahoo).
ECB_TOPUP = []
if 'DEXUSEU' in S and 'DEXUSEU' not in SOURCE and not args.offline:
    try:
        import re, urllib.request
        x = urllib.request.urlopen('https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist-90d.xml', timeout=20).read().decode()
        ecb = {}
        for day, body in re.findall(r"<Cube time=['\"](\d{4}-\d{2}-\d{2})['\"]>(.*?)</Cube>", x, re.S):
            m_ = re.search(r"currency=['\"]USD['\"] rate=['\"]([0-9.]+)['\"]", body)
            if m_: ecb[pd.Timestamp(day)] = float(m_.group(1))
        add = pd.Series(ecb).sort_index()
        add = add[(add.index > S['DEXUSEU'].index[-1]) & (add.index < TODAY)]
        if len(add):
            S['DEXUSEU'] = pd.concat([S['DEXUSEU'], add]).sort_index(); ECB_TOPUP = [d.date().isoformat() for d in add.index]
            log('DEXUSEU topped up from ECB reference rates', ECB_TOPUP)
    except Exception as e:
        log('WARN ECB EUR/USD top-up', e)
# refresh our copy of the roll's series (weekly runs, or when a copy is missing) from FRED data only, so it stays the official series
if not args.offline:
    os.makedirs(FRED_CACHE, exist_ok=True)
    for sid in CACHED:
        p = os.path.join(FRED_CACHE, sid + '.csv')
        if sid in S and sid not in SOURCE and (args.weekly or not os.path.exists(p)):
            S[sid].rename('v').rename_axis('date').to_csv(p, float_format='%.4f')
GH = 'https://raw.githubusercontent.com/datasets/'
os.makedirs('work', exist_ok=True)
fund_ok = True
try:
    open('work/fin.csv', 'w').write(get_text(GH + 's-and-p-500-companies-financials/main/data/constituents-financials.csv', 'fin.csv'))
    open('work/cons.csv', 'w').write(get_text(GH + 's-and-p-500-companies/main/data/constituents.csv', 'cons.csv'))
except Exception as e:
    fund_ok = False; log('WARN fundamentals', e); print(f'::warning::S&P 500 lists/fundamentals download failed ({str(e)[:150]})')

last = lambda s: (float(s.iloc[-1]), s.index[-1].strftime('%Y-%m-%d'))

# ---------------------------------------------------------------- daily: market gauges (the US macro readings behind the meter)
KEEP_GAUGES = ['vix', 'curve', 'sahm', 'unrate', 'hy', 'nfci', 'fed', 'ten', 'cpi']
ind = [r for r in load('indicators', []) if r['key'] in KEEP_GAUGES]
byk = {r['key']: r for r in ind}
def setk(key, value, display, status=None, asof=None, meaning=None):
    if key not in byk: return
    r = byk[key]; r['value'] = value; r['display'] = display
    if status: r['status'] = status
    if asof: r['asof'] = asof
    if meaning: r['meaning'] = meaning
if 'VIXCLS' in S:
    v, d = last(S['VIXCLS']); setk('vix', v, f'{v:.1f}', 'good' if v >= 30 else 'warn' if v >= 20 else 'neutral', d,
                                  'Panic: historically a good entry.' if v >= 30 else 'Nervous.' if v >= 20 else 'Calm. No panic discount.')
if 'T10Y3M' in S:
    v, d = last(S['T10Y3M']); setk('curve', v, f'{v:+.2f} pp', 'good' if v >= 0 else 'bad', d, 'Positive: no recession warning from bonds.' if v >= 0 else 'Inverted: long rates below short rates, a classic recession warning.')
if 'SAHMREALTIME' in S:
    v, d = last(S['SAHMREALTIME']); setk('sahm', v, f'{v:.2f}', 'bad' if v >= 0.5 else 'warn' if v >= 0.3 else 'good', d, 'Recession signal: unemployment has risen fast.' if v >= 0.5 else 'Unemployment is rising; close to the warning level.' if v >= 0.3 else 'Unemployment is not rising fast enough to signal a recession.')
if 'UNRATE' in S:
    u = S['UNRATE']; v, d = last(u); prev = float(u.iloc[-13]) if len(u) > 13 else v
    setk('unrate', v, f'{v:.1f}%', 'neutral', d, f'{v - prev:+.1f} points vs a year ago.')
if 'BAMLH0A0HYM2' in S:
    v, d = last(S['BAMLH0A0HYM2']); setk('hy', v, f'{v:.2f} pp', 'bad' if v >= 5 else 'warn' if v >= 4 else 'good', d, 'Credit stress: lenders demand a high premium.' if v >= 5 else 'Somewhat elevated risk premium.' if v >= 4 else 'Lenders see little default risk.')
if 'NFCI' in S:
    v, d = last(S['NFCI']); setk('nfci', v, f'{v:.2f}', 'bad' if v > 0 else 'good', d, 'Tighter than average: money is harder to get.' if v > 0 else 'Looser than average: money is easy to get.')
if 'DFF' in S:
    f_ = S['DFF']; v, d = last(f_); p_ = float(f_[f_.index <= f_.index[-1] - pd.Timedelta(days=180)].iloc[-1]) if len(f_) > 200 else v
    setk('fed', v, f'{v:.2f}%', 'warn' if v > p_ + 0.1 else 'good' if v < p_ - 0.1 else 'neutral', d, f'{"Up" if v > p_ + 0.1 else "Down" if v < p_ - 0.1 else "Unchanged"} vs six months ago ({p_:.2f}%).')
if 'DGS10' in S:
    v, d = last(S['DGS10']); setk('ten', v, f'{v:.2f}%', 'bad' if v >= 5 else 'warn' if v >= 4.5 else 'neutral', d, 'High: safe bonds compete hard with stocks.' if v >= 4.5 else 'Moderate long-term rates.')
if 'CPIAUCSL' in S:
    c = S['CPIAUCSL']; yoy = c.iloc[-1] / c[c.index <= c.index[-1] - pd.DateOffset(months=12)].iloc[-1] - 1
    setk('cpi', round(yoy * 100, 2), f'{yoy * 100:.1f}%', 'warn' if yoy > 0.025 else 'good', c.index[-1].strftime('%Y-%m-%d'), 'Above the Fed\'s 2% target.' if yoy > 0.025 else 'Close to the Fed\'s 2% target.')
if ind: save('indicators', ind)

# ---------------------------------------------------------------- daily: markets table
def market_row(key, name, group, s, unit='', note=''):
    s = s.dropna()
    if s.empty: return None
    last_v, last_d = float(s.iloc[-1]), s.index[-1]
    def chg(days):
        past = s[s.index <= last_d - pd.Timedelta(days=days)]
        return round((last_v / float(past.iloc[-1]) - 1) * 100, 2) if len(past) else None
    ytd_base = s[s.index < pd.Timestamp(year=last_d.year, month=1, day=1)]
    yr = s[s.index > last_d - pd.Timedelta(days=365)]
    ma200 = float(s.iloc[-200:].mean()) if len(s) >= 200 else None
    wk = s.groupby(s.index.to_period('W')).tail(1).iloc[-53:]
    ath = float(s.max()); ath_date = s.idxmax()
    lr = None; first = s.index[0]
    if (last_d - first).days > 3650:
        yrs = (last_d - first).days / 365.25; lr = round(((last_v / float(s.iloc[0])) ** (1 / yrs) - 1) * 100, 1)
    eq = s / s.cummax() - 1
    return dict(key=key, name=name, group=group, last=round(last_v, 4 if last_v < 10 else 2), date=last_d.strftime('%Y-%m-%d'),
                w1=chg(7), w4=chg(28), ytd=round((last_v / float(ytd_base.iloc[-1]) - 1) * 100, 2) if len(ytd_base) else None, y1=chg(365),
                from_high_52w=round((last_v / float(yr.max()) - 1) * 100, 2), from_ath=round((last_v / ath - 1) * 100, 2), ath_date=ath_date.strftime('%Y-%m-%d'),
                trend='Above' if ma200 and last_v >= ma200 else 'Below' if ma200 else None, since=first.strftime('%Y'), cagr_since=lr,
                max_dd=round(float(eq.min()) * 100, 1), spark=[round(float(v), 2) for v in wk.values], unit=unit, note=note)
mk = []
if 'SP500' in S:
    mk.append(market_row('spx', 'S&P 500', 'US stocks', S['SP500'], 'pts', f'(today from {SOURCE["SP500"]}: FRED unavailable)' if 'SP500' in SOURCE else ''))
for sid, key, name, group, unit, note in [('NASDAQCOM', 'nasdaq', 'Nasdaq Composite', 'US stocks', 'pts', ''), ('NASDAQ100', 'ndx', 'Nasdaq-100', 'US stocks', 'pts', 'Largest 100 non-financial Nasdaq stocks'),
                                          ('DJIA', 'dow', 'Dow Jones Industrial Average', 'US stocks', 'pts', '30 large US companies'), ('NIKKEI225', 'nikkei', 'Nikkei 225', 'World stocks', 'pts', 'Japan, in yen'),
                                          ('DEXUSEU', 'eurusd', 'Euro / US dollar', 'Currencies & commodities', '$ per €', 'Up = euro stronger, which lowers your US returns in euros'),
                                          ('DTWEXBGS', 'usd', 'US dollar index (broad)', 'Currencies & commodities', 'index', ''), ('DCOILBRENTEU', 'brent', 'Brent crude oil', 'Currencies & commodities', '$/barrel', ''),
                                          ('CBBTCUSD', 'btc', 'Bitcoin', 'Currencies & commodities', '$', 'Highly volatile; for context only')]:
    if sid in S:
        r = market_row(key, name, group, S[sid], unit, (note + ' ' if note else '') + (f'(today from {SOURCE[sid]}: FRED unavailable)' if sid in SOURCE else '') + ('(latest days: ECB reference rate)' if sid == 'DEXUSEU' and ECB_TOPUP else ''))
        if r: mk.append(r)
if mk:
    # keep last known rows for any market whose source failed today, so a failed download never removes it
    have = {m['key'] for m in mk if m}
    kept = [dict(r, note=(r.get('note') or '') + (' ' if r.get('note') else '') + '(not updated: source unavailable)') if '(not updated' not in (r.get('note') or '') else r
            for r in (load('markets', []) or []) if r.get('key') not in have]
    if kept: log('WARN markets kept from last run:', [r['key'] for r in kept])
    save('markets', [m for m in mk if m] + kept)

# ---------------------------------------------------------------- weekly roll (Saturday run)
if args.weekly:
    # the roll's history needs the official series: Yahoo is fine for the S&P 500 and VIX (same index), but the yield curve
    # from ^TNX-^IRX flips sign around 0 in some weeks (changed ~100 backtest rows on 19 Dec 2026), so only FRED or our FRED copy.
    bad = [k for k in NEED if k not in S or (k not in ('SP500', 'VIXCLS') and SOURCE.get(k) == 'Yahoo')]
    if not fund_ok or bad:
        log('ERROR weekly roll skipped: missing', bad, 'fundamentals' if not fund_ok else '')
        print('::error::Weekly roll skipped: missing ' + ', '.join(bad + ([] if fund_ok else ['S&P 500 lists/fundamentals'])) + '. Last week\'s decision is kept; the Sunday retry will try again.')
        open('work/summary.md', 'w').write('### Weekly roll skipped\n\nA data source failed; previous data kept.\n')
        sys.exit(0)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import indexpilot
    try:
        out, summary = indexpilot.run(S, D, args.research, 'work/fin.csv', 'work/cons.csv', log, args.offline)
    except Exception as e:
        import traceback; traceback.print_exc()
        print(f'::error::Weekly roll failed ({e}). Nothing was overwritten; the Sunday retry will try again.')
        open('work/summary.md', 'w').write(f'### Weekly roll failed\n\n{e}\n\nNothing was overwritten.\n')
        sys.exit(0)
    for n, obj in out.items(): save(n, obj)
    # what the roll was built from; the workflow redoes a weekend roll that had to use fallbacks
    json.dump({'decided_on': summary['date'], 'at': NOW, 'fallbacks': {k: SOURCE[k] for k in NEED if k in SOURCE}},
              open(os.path.join(args.research, 'last_roll.json'), 'w'), indent=1)
    # archive this week's prices of the ranked stocks (our own price history for testing the picks later)
    try:
        yr_file = os.path.join(D, 'archive', f'prices_{summary["date"][:4]}.json'); os.makedirs(os.path.dirname(yr_file), exist_ok=True)
        arc = json.load(open(yr_file)) if os.path.exists(yr_file) else {}
        arc[summary['date']] = {r['ticker']: r['price'] for r in out['pick_rank'] if r.get('price') is not None}
        arc[summary['date']].update({r['etf']: r['price'] for r in out['index_rank']})
        json.dump(arc, open(yr_file, 'w'), separators=(',', ':')); log('archived prices for', len(arc[summary['date']]), 'tickers')
    except Exception as e: log('WARN price archive', e)
    b = summary['bt']
    open('work/summary.md', 'w').write(
        f"### Week of {summary['week_of']}\n\n- **Main index: {summary['pick']}** ({summary['etf']}){' (switched this week)' if summary['switched'] else ''}\n"
        f"- **Buy €{summary['amount']}** ({summary['tier']})\n- Signal strength **{summary['meter']:+d}** ({summary['label']})\n"
        f"- Demo account: €{summary['demo_value']} from €{summary['demo_invested']} deposited (same deposits in MSCI World: €{summary['demo_bench']}), {summary['trades']} trades this week\n"
        f"- Holdings: {', '.join(f'{t} {w}' for t, w, e in summary['positions'])}\n"
        f"- Extra profit record: last week €{summary['extra_week']}, total €{summary['extra_total']}\n"
        f"- Backtest of the pick since 2012: {b['cagr']}%/yr, worst fall {b['max_dd']}%\n")
log('done')
