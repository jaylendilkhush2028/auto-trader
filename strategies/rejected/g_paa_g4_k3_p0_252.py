"""Backlog idea #2516 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 3 of SPY/QQQ/EFA/EEM above their 252-day average, protection 0
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2516
    family = "protective_aa"
    description = "Keller PAA: top 3 of SPY/QQQ/EFA/EEM above their 252-day average, protection 0"
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "EFA", "EEM", "IEF"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'EFA', 'EEM'], 'safe': ['IEF'], 'top_k': 3, 'protection': 0, 'n': 252}
    overlays = []
