"""Research E019/E020 (R2): buffer sensitivity of the risk-adjusted index rule (E002).
Same engine as r6_top2.py: ETF 2012-today (weekly, euros) and regional 1991-today (monthly, US dollars).
Buffers 0.15 / 0.25 (current) / 0.35. No look-ahead: scores use data known at each close, the next period's return is earned.
Prints JSON before costs and with 0.2% per switch."""
import json, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r6_top2 as R

def run(sc, nxt, per_year, split, index_of_next):
    out = {}
    for buf in (0.15, 0.25, 0.35):
        p = R.one(sc, buf)
        r = pd.Series([np.mean([nxt.loc[d, k] for k in ks]) for d, ks in p.items()], index=[index_of_next(d) for d in p.index]).dropna()
        p.index = [index_of_next(d) for d in p.index]; p = p.loc[r.index]
        out[f'buffer_{buf}'] = {'before_costs': R.stats(r, p, per_year, split), 'cost_0.2pct': R.stats(r, p, per_year, split, 0.002)}
    return out

R.run = run
if __name__ == '__main__':
    print(json.dumps({'etf': R.etf(), 'regional': R.regional()}, indent=1))
