"""Backlog idea #374653 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA on the 9 SPDR sectors: 63-day momentum, low vol, low correlation; top 2 | slight adjustment: wv default -> 0.4.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374653
    family = "generalized_momentum"
    description = "Keller FAA on the 9 SPDR sectors: 63-day momentum, low vol, low correlation; top 2 | slight adjustment: wv default -> 0.4."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'n': 63, 'top_k': 2, 'wv': 0.4}
    overlays = []
