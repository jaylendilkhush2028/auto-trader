"""Backlog idea #2108 (canary_aa). Generated from research/backlog.jsonl.

Keller DAA: top 1 of SPY/QQQ/EFA/EEM; each negative canary (EEM/AGG) moves half to SHY/IEF/LQD
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2108
    family = "canary_aa"
    description = "Keller DAA: top 1 of SPY/QQQ/EFA/EEM; each negative canary (EEM/AGG) moves half to SHY/IEF/LQD"
    source = "Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"
    symbols = ["SPY", "QQQ", "EFA", "EEM", "AGG", "SHY", "IEF", "LQD"]
    trade_symbols = ["SPY", "QQQ", "EFA", "EEM", "SHY", "IEF", "LQD"]
    params = {'risky': ['SPY', 'QQQ', 'EFA', 'EEM'], 'canary': ['EEM', 'AGG'], 'safe': ['SHY', 'IEF', 'LQD'], 'top_k': 1}
    overlays = []
