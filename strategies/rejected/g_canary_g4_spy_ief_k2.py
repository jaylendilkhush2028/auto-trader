"""Backlog idea #2182 (canary_aa). Generated from research/backlog.jsonl.

Keller DAA: top 2 of SPY/QQQ/EFA/EEM; each negative canary (SPY/IEF) moves half to SHY/IEF/LQD
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2182
    family = "canary_aa"
    description = "Keller DAA: top 2 of SPY/QQQ/EFA/EEM; each negative canary (SPY/IEF) moves half to SHY/IEF/LQD"
    source = "Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"
    symbols = ["SPY", "QQQ", "EFA", "EEM", "IEF", "SHY", "LQD"]
    trade_symbols = ["SPY", "QQQ", "EFA", "EEM", "SHY", "IEF", "LQD"]
    params = {'risky': ['SPY', 'QQQ', 'EFA', 'EEM'], 'canary': ['SPY', 'IEF'], 'safe': ['SHY', 'IEF', 'LQD'], 'top_k': 2}
    overlays = []
