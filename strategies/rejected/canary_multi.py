"""Backlog idea #47 (canary_aa). Generated from research/backlog.jsonl.

Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47
    family = "canary_aa"
    description = "Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD on a 10-ETF multi-asset set."
    source = "Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "SHY", "LQD"]
    trade_symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "SHY", "IEF", "LQD"]
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD'], 'canary': ['EEM', 'IEF'], 'safe': ['SHY', 'IEF', 'LQD']}
    overlays = []
