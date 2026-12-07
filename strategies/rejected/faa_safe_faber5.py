"""Backlog idea #760 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA with IEF as the safe slot when momentum is negative on Faber's 5 asset classes.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 760
    family = "generalized_momentum"
    description = "Keller FAA with IEF as the safe slot when momentum is negative on Faber's 5 asset classes."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'EFA', 'VNQ', 'DBC'], 'safe': ['IEF']}
    overlays = []
