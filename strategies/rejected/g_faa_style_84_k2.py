"""Backlog idea #3699 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA on US style ETFs (value/growth/size): 84-day momentum, low vol, low correlation; top 2
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3699
    family = "generalized_momentum"
    description = "Keller FAA on US style ETFs (value/growth/size): 84-day momentum, low vol, low correlation; top 2"
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {'n': 84, 'top_k': 2}
    overlays = []
