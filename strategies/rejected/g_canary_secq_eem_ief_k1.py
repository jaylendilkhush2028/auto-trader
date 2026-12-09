"""Backlog idea #2907 (canary_aa). Generated from research/backlog.jsonl.

Keller DAA: top 1 of XLK/XLF/XLE/XLV/XLY/XLP/XLI/XLU/XLB/QQQ/SMH; each negative canary (EEM/IEF) moves half to SHY/IEF/LQD
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2907
    family = "canary_aa"
    description = "Keller DAA: top 1 of XLK/XLF/XLE/XLV/XLY/XLP/XLI/XLU/XLB/QQQ/SMH; each negative canary (EEM/IEF) moves half to SHY/IEF/LQD"
    source = "Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "EEM", "IEF", "SHY", "LQD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "SHY", "IEF", "LQD"]
    params = {'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SMH'], 'canary': ['EEM', 'IEF'], 'safe': ['SHY', 'IEF', 'LQD'], 'top_k': 1}
    overlays = []
