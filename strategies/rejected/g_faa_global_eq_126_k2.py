"""Backlog idea #3464 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA on 6 global equity ETFs: 126-day momentum, low vol, low correlation; top 2
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3464
    family = "generalized_momentum"
    description = "Keller FAA on 6 global equity ETFs: 126-day momentum, low vol, low correlation; top 2"
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ"]
    trade_symbols = []
    params = {'n': 126, 'top_k': 2}
    overlays = []
