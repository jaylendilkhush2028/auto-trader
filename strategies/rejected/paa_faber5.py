"""Backlog idea #294 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on Faber's 5 asset classes.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 294
    family = "protective_aa"
    description = "Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on Faber's 5 asset classes."
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'EFA', 'VNQ', 'DBC'], 'safe': ['IEF'], 'top_k': 2}
    overlays = []
