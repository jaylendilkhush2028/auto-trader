"""Backlog idea #342 (xs_13612w). Generated from research/backlog.jsonl.

Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on Faber's 5 asset classes.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 342
    family = "xs_13612w"
    description = "Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY on Faber's 5 asset classes."
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'EFA', 'VNQ', 'DBC'], 'safe': ['IEF', 'SHY']}
    overlays = []
