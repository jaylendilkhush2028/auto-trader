"""Backlog idea #2440 (vigilant_aa). Generated from research/backlog.jsonl.

Keller VAA: top 1 of SPY/QQQ/EFA/EEM by 13612W unless 3+ are negative, then the best of TLT/IEF/SHY
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2440
    family = "vigilant_aa"
    description = "Keller VAA: top 1 of SPY/QQQ/EFA/EEM by 13612W unless 3+ are negative, then the best of TLT/IEF/SHY"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "EFA", "EEM", "TLT", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'EFA', 'EEM'], 'safe': ['TLT', 'IEF', 'SHY'], 'top_k': 1, 'breadth': 3}
    overlays = []
