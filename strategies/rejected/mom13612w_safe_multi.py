"""Backlog idea #142 (xs_13612w). Generated from research/backlog.jsonl.

Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142
    family = "xs_13612w"
    description = "Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on a 10-ETF multi-asset set."
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD'], 'safe': ['IEF', 'SHY']}
    overlays = []
