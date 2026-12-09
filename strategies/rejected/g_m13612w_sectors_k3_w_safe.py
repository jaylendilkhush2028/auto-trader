"""Backlog idea #2657 (xs_13612w). Generated from research/backlog.jsonl.

Top 3 of the 9 SPDR sectors by 13612W momentum; negative slots go to IEF
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2657
    family = "xs_13612w"
    description = "Top 3 of the 9 SPDR sectors by 13612W momentum; negative slots go to IEF"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = []
    params = {'top_k': 3, 'freq': 'W', 'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'safe': ['IEF']}
    overlays = []
