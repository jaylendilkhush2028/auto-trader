"""Backlog idea #9395 (canary_aa). Generated from research/backlog.jsonl.

Keller DAA: top 4 of QQQ/XLK/SMH/XLY/XLV/IWM; each negative canary (EEM/AGG) moves half to SHY/IEF/LQD | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9395
    family = "canary_aa"
    description = "Keller DAA: top 4 of QQQ/XLK/SMH/XLY/XLV/IWM; each negative canary (EEM/AGG) moves half to SHY/IEF/LQD | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "EEM", "AGG", "SHY", "IEF", "LQD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY", "IEF", "LQD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'canary': ['EEM', 'AGG'], 'safe': ['SHY', 'IEF', 'LQD'], 'top_k': 4}
    overlays = ['market_trend']
