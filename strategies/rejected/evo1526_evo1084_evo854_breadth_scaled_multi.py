"""Backlog idea #1526 (breadth_scaled). Generated from research/backlog.jsonl.

SPY weight = share of multi above their 200-day (in quarter steps), the rest in IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 200 -> 300 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1526
    family = "breadth_scaled"
    description = "SPY weight = share of multi above their 200-day (in quarter steps), the rest in IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 200 -> 300 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 300}
    overlays = ['crash_vol', 'market_trend']
