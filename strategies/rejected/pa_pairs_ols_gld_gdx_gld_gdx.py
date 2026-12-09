"""Backlog idea #13073 (pairs_ols). Generated from research/backlog.jsonl.

[33 Pairs / 46 Pairs mean reversion] Rolling-hedge-ratio spread z-score, long/short the spread. On GLD, GDX (daily), settings {'a': 'GLD', 'b': 'GDX'}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13073
    family = "pairs_ols"
    description = "[33 Pairs / 46 Pairs mean reversion] Rolling-hedge-ratio spread z-score, long/short the spread. On GLD, GDX (daily), settings {'a': 'GLD', 'b': 'GDX'}."
    source = "Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006); Vidyamurthy, 'Pairs Trading' (2004) https://doi.org/10.1093/rfs/hhj020"
    symbols = ["GLD", "GDX"]
    trade_symbols = []
    params = {'a': 'GLD', 'b': 'GDX'}
    overlays = []
