"""Backlog idea #372964 (xs_13612w). Generated from research/backlog.jsonl.

Hold the top 3 of 18 country ETFs by 13612W momentum | slight adjustment: market EWJ/EWG/EWU/EWC -> XLK/XLF/XLE/XLV...; top_k 3 -> 5.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372964
    family = "xs_13612w"
    description = "Hold the top 3 of 18 country ETFs by 13612W momentum | slight adjustment: market EWJ/EWG/EWU/EWC -> XLK/XLF/XLE/XLV...; top_k 3 -> 5."
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'top_k': 5, 'freq': 'M', 'abs_filter': False}
    overlays = []
