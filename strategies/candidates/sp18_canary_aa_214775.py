"""Backlog idea #216354 (canary_aa). Generated from research/backlog.jsonl.

Keller DAA: top 4 of QQQ/XLK/SMH/XLY/XLV/IWM; each negative canary (EEM/AGG) moves half to SHY/IEF/LQD | sprint 18 (tactical_allocation) variation: SHY -> TLT; add overlay vol_target; add overlay market_trend.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216354
    family = "canary_aa"
    description = "Keller DAA: top 4 of QQQ/XLK/SMH/XLY/XLV/IWM; each negative canary (EEM/AGG) moves half to SHY/IEF/LQD | sprint 18 (tactical_allocation) variation: SHY -> TLT; add overlay vol_target; add overlay market_trend."
    source = "Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "EEM", "AGG", "SHY", "IEF", "LQD", "SPY", "TLT"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "TLT", "IEF", "LQD"]
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'canary': ['EEM', 'AGG'], 'safe': ['TLT', 'IEF', 'LQD'], 'top_k': 2}
    overlays = ['crash_vol', 'vol_target', 'market_trend']
