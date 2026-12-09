"""Backlog idea #4053 (xs_13612w). Generated from research/backlog.jsonl.

Hold the top 2 of 10 industry ETFs by 13612W momentum
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4053
    family = "xs_13612w"
    description = "Hold the top 2 of 10 industry ETFs by 13612W momentum"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {'top_k': 2, 'freq': 'W', 'abs_filter': False}
    overlays = []
