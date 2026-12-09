"""Backlog idea #3337 (xs_13612w). Generated from research/backlog.jsonl.

Hold the top 1 of 6 growth-heavy equity ETFs by 13612W momentum if positive
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3337
    family = "xs_13612w"
    description = "Hold the top 1 of 6 growth-heavy equity ETFs by 13612W momentum if positive"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {'top_k': 1, 'freq': 'M', 'abs_filter': True}
    overlays = []
