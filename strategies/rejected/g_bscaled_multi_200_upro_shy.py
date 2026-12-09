"""Backlog idea #8607 (breadth_scaled). Generated from research/backlog.jsonl.

UPRO weight = share of a 10-ETF multi-asset set above their 200-day average (quarter steps), the rest in SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8607
    family = "breadth_scaled"
    description = "UPRO weight = share of a 10-ETF multi-asset set above their 200-day average (quarter steps), the rest in SHY"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "SHY"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'SHY'}
    overlays = []
