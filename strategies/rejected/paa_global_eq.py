"""Backlog idea #112 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on 6 global equity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112
    family = "protective_aa"
    description = "Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on 6 global equity ETFs."
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ'], 'safe': ['IEF'], 'top_k': 3}
    overlays = []
