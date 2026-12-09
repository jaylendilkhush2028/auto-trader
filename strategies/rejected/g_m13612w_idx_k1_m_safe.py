"""Backlog idea #5221 (xs_13612w). Generated from research/backlog.jsonl.

Top 1 of SPY/QQQ/IWM/DIA by 13612W momentum; negative slots go to IEF
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5221
    family = "xs_13612w"
    description = "Top 1 of SPY/QQQ/IWM/DIA by 13612W momentum; negative slots go to IEF"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "DIA", "IEF"]
    trade_symbols = []
    params = {'top_k': 1, 'freq': 'M', 'risky': ['SPY', 'QQQ', 'IWM', 'DIA'], 'safe': ['IEF']}
    overlays = []
