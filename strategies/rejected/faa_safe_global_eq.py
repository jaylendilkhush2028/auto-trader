"""Backlog idea #334 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA with IEF as the safe slot when momentum is negative on 6 global equity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 334
    family = "generalized_momentum"
    description = "Keller FAA with IEF as the safe slot when momentum is negative on 6 global equity ETFs."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ'], 'safe': ['IEF']}
    overlays = []
