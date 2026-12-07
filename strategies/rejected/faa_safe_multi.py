"""Backlog idea #325 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA with IEF as the safe slot when momentum is negative on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325
    family = "generalized_momentum"
    description = "Keller FAA with IEF as the safe slot when momentum is negative on a 10-ETF multi-asset set."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD'], 'safe': ['IEF']}
    overlays = []
