"""Backlog idea #13080 (pairs_ols). Generated from research/backlog.jsonl.

[33 Pairs / 46 Pairs mean reversion] Rolling-hedge-ratio spread z-score, long/short the spread. On XLE, XOP (daily), settings {'a': 'XLE', 'b': 'XOP', 'long_only': True}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13080
    family = "pairs_ols"
    description = "[33 Pairs / 46 Pairs mean reversion] Rolling-hedge-ratio spread z-score, long/short the spread. On XLE, XOP (daily), settings {'a': 'XLE', 'b': 'XOP', 'long_only': True}."
    source = "Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006); Vidyamurthy, 'Pairs Trading' (2004) https://doi.org/10.1093/rfs/hhj020"
    symbols = ["XLE", "XOP"]
    trade_symbols = []
    params = {'a': 'XLE', 'b': 'XOP', 'long_only': True}
    overlays = []
