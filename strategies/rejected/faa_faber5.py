"""Backlog idea #703 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 2 if positive on Faber's 5 asset classes.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 703
    family = "generalized_momentum"
    description = "Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 2 if positive on Faber's 5 asset classes."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
