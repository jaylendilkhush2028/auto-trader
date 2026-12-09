"""Backlog idea #2065 (xs_13612w). Generated from research/backlog.jsonl.

Hold the top 1 of the 9 SPDR sectors by 13612W momentum if positive
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2065
    family = "xs_13612w"
    description = "Hold the top 1 of the 9 SPDR sectors by 13612W momentum if positive"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'top_k': 1, 'freq': 'M', 'abs_filter': True}
    overlays = []
