"""Backlog idea #731 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA with IEF as the safe slot when momentum is negative on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 731
    family = "generalized_momentum"
    description = "Keller FAA with IEF as the safe slot when momentum is negative on the 9 SPDR sectors."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'safe': ['IEF']}
    overlays = []
