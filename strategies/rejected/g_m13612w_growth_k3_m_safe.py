"""Backlog idea #3722 (xs_13612w). Generated from research/backlog.jsonl.

Top 3 of 6 growth-heavy equity ETFs by 13612W momentum; negative slots go to IEF
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3722
    family = "xs_13612w"
    description = "Top 3 of 6 growth-heavy equity ETFs by 13612W momentum; negative slots go to IEF"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    trade_symbols = []
    params = {'top_k': 3, 'freq': 'M', 'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF']}
    overlays = []
