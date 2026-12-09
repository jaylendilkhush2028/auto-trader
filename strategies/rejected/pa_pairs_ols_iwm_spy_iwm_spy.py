"""Backlog idea #13064 (pairs_ols). Generated from research/backlog.jsonl.

[33 Pairs / 46 Pairs mean reversion] Rolling-hedge-ratio spread z-score, long/short the spread. On IWM, SPY (daily), settings {'a': 'IWM', 'b': 'SPY'}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13064
    family = "pairs_ols"
    description = "[33 Pairs / 46 Pairs mean reversion] Rolling-hedge-ratio spread z-score, long/short the spread. On IWM, SPY (daily), settings {'a': 'IWM', 'b': 'SPY'}."
    source = "Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006); Vidyamurthy, 'Pairs Trading' (2004) https://doi.org/10.1093/rfs/hhj020"
    symbols = ["IWM", "SPY"]
    trade_symbols = []
    params = {'a': 'IWM', 'b': 'SPY'}
    overlays = []
