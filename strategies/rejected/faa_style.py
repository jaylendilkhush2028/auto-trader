"""Backlog idea #414 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on US style ETFs (value/growth/size).
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 414
    family = "generalized_momentum"
    description = "Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on US style ETFs (value/growth/size)."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {}
    overlays = []
