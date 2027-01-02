"""R7 (pre-registered E021/E022, 2 Jan 2027): drawdown stop on the Free Money stand-in.

Stand-in = US top-10% momentum decile (Kenneth French 10_Portfolios_Prior_12_2, value-weighted, monthly),
cached in research_data/mom_deciles.csv (hi, lo, mkt, rf as decimals).
Variant: at a month-end close at least STOP below the strategy's running peak, move to T-bills;
back in after a month-end close above its 10-month average. Decisions use only month-end data known then
(the signal at the end of month t sets the position for month t+1). 0.2% per switch. The peak and the
10-month average track the decile itself (what you would hold), also while out.
Per-stock stops (the live Keepers rule) cannot be tested on portfolio data: this is an analog only.
Usage: python3 tools/research/r7_stop.py [research_data/mom_deciles.csv]
"""
import sys
import numpy as np
import pandas as pd

COST = 0.002


def run(df, stop):
    hi, rf = df['hi'].values, df['rf'].values
    idx = np.cumprod(1 + hi)
    peak, inn, out, sw = idx[0], True, [], 0
    for t in range(len(hi)):
        r = hi[t] if inn else rf[t]
        # decision at the end of month t for month t+1
        peak = max(peak, idx[t])
        ma = idx[max(0, t - 9):t + 1].mean()
        new = inn
        if stop is not None:
            if inn and idx[t] <= peak * (1 - stop): new = False
            elif not inn and t >= 9 and idx[t] > ma: new, peak = True, idx[t]
        if new != inn:
            r -= COST; sw += 1
        out.append(r); inn = new
    return pd.Series(out, index=df.index), sw


def stats(r, rf):
    n = len(r)
    cagr = (np.prod(1 + r)) ** (12 / n) - 1
    ex = r - rf
    sharpe = ex.mean() / ex.std() * np.sqrt(12)
    g = np.cumprod(1 + r); dd = (g / np.maximum.accumulate(g) - 1).min()
    return round(100 * cagr, 1), round(sharpe, 2), round(100 * dd, 1)


def main():
    p = sys.argv[1] if len(sys.argv) > 1 else 'research_data/mom_deciles.csv'
    df = pd.read_csv(p, dtype={'month': str}).set_index('month')
    h = len(df) // 2
    parts = {'all': df.index, 'first': df.index[:h], 'second': df.index[h:]}
    print(f'US top-decile momentum {df.index[0]}-{df.index[-1]}; halves split at {df.index[h]}')
    res = {}
    for name, stop in (('no stop (stand-in)', None), ('E021 stop 25%', 0.25), ('E022 stop 15%', 0.15)):
        r, sw = run(df, stop)
        row = {k: stats(r.loc[ix].values, df.loc[ix, 'rf'].values) for k, ix in parts.items()}
        res[name] = row
        print(f'{name:20s} ' + '  '.join(f'{k}: {v[0]}%/yr Sh {v[1]} dd {v[2]}%' for k, v in row.items()) + f'  switches {sw} ({sw / (len(df) / 12):.2f}/yr)')
    base = res['no stop (stand-in)']
    for name in ('E021 stop 25%', 'E022 stop 15%'):
        ok = all(res[name][k][0] - base[k][0] >= 0.3 and res[name][k][1] - base[k][1] >= 0.03 for k in parts)
        print(name, 'PASSES on US' if ok else 'FAILS on US', {k: (round(res[name][k][0] - base[k][0], 1), round(res[name][k][1] - base[k][1], 2)) for k in parts})


if __name__ == '__main__':
    main()
