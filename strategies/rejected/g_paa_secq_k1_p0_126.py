"""Backlog idea #3675 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 1 of XLK/XLF/XLE/XLV/XLY/XLP/XLI/XLU/XLB/QQQ/SMH above their 126-day average, protection 0
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3675
    family = "protective_aa"
    description = "Keller PAA: top 1 of XLK/XLF/XLE/XLV/XLY/XLP/XLI/XLU/XLB/QQQ/SMH above their 126-day average, protection 0"
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "IEF"]
    trade_symbols = []
    params = {'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SMH'], 'safe': ['IEF'], 'top_k': 1, 'protection': 0, 'n': 126}
    overlays = []
