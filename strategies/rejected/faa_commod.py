"""Backlog idea #668 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 2 if positive on 6 commodity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 668
    family = "generalized_momentum"
    description = "Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 2 if positive on 6 commodity ETFs."
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
