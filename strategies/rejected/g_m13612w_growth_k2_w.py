"""Backlog idea #3582 (xs_13612w). Generated from research/backlog.jsonl.

Hold the top 2 of 6 growth-heavy equity ETFs by 13612W momentum
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3582
    family = "xs_13612w"
    description = "Hold the top 2 of 6 growth-heavy equity ETFs by 13612W momentum"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {'top_k': 2, 'freq': 'W', 'abs_filter': False}
    overlays = []
