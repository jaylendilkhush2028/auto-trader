"""Backlog idea #260 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on 10 industry ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 260
    family = "generalized_momentum"
    description = "Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive on 10 industry ETFs."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {}
    overlays = []
