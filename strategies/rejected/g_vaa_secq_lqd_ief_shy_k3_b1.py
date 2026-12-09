"""Backlog idea #4403 (vigilant_aa). Generated from research/backlog.jsonl.

Keller VAA: top 3 of XLK/XLF/XLE/XLV/XLY/XLP/XLI/XLU/XLB/QQQ/SMH by 13612W unless 1+ are negative, then the best of LQD/IEF/SHY
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4403
    family = "vigilant_aa"
    description = "Keller VAA: top 3 of XLK/XLF/XLE/XLV/XLY/XLP/XLI/XLU/XLB/QQQ/SMH by 13612W unless 1+ are negative, then the best of LQD/IEF/SHY"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "LQD", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SMH'], 'safe': ['LQD', 'IEF', 'SHY'], 'top_k': 3, 'breadth': 1}
    overlays = []
