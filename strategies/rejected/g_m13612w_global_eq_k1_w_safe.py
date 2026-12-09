"""Backlog idea #4378 (xs_13612w). Generated from research/backlog.jsonl.

Top 1 of 6 global equity ETFs by 13612W momentum; negative slots go to IEF
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4378
    family = "xs_13612w"
    description = "Top 1 of 6 global equity ETFs by 13612W momentum; negative slots go to IEF"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "IEF"]
    trade_symbols = []
    params = {'top_k': 1, 'freq': 'W', 'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ'], 'safe': ['IEF']}
    overlays = []
