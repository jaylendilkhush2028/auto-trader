"""Backlog idea #2626 (canary_aa). Generated from research/backlog.jsonl.

Keller DAA: top 2 of QQQ/XLK/SMH/XLY/XLV/IWM; each negative canary (SPY/IEF) moves half to SHY/IEF/LQD
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2626
    family = "canary_aa"
    description = "Keller DAA: top 2 of QQQ/XLK/SMH/XLY/XLV/IWM; each negative canary (SPY/IEF) moves half to SHY/IEF/LQD"
    source = "Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SPY", "IEF", "SHY", "LQD"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY", "IEF", "LQD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'canary': ['SPY', 'IEF'], 'safe': ['SHY', 'IEF', 'LQD'], 'top_k': 2}
    overlays = []
