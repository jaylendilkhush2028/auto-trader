"""Backlog idea #223 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 223
    family = "protective_aa"
    description = "Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on the 9 SPDR sectors."
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'safe': ['IEF'], 'top_k': 4}
    overlays = []
