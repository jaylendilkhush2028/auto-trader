"""Backlog idea #46 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 46
    family = "protective_aa"
    description = "Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on a 10-ETF multi-asset set."
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD'], 'safe': ['IEF'], 'top_k': 4}
    overlays = []
