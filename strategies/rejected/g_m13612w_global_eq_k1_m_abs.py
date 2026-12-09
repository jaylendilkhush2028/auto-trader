"""Backlog idea #4290 (xs_13612w). Generated from research/backlog.jsonl.

Hold the top 1 of 6 global equity ETFs by 13612W momentum if positive
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4290
    family = "xs_13612w"
    description = "Hold the top 1 of 6 global equity ETFs by 13612W momentum if positive"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ"]
    trade_symbols = []
    params = {'top_k': 1, 'freq': 'M', 'abs_filter': True}
    overlays = []
