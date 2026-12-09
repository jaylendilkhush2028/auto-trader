"""Backlog idea #8619 (breadth_scaled). Generated from research/backlog.jsonl.

TQQQ weight = share of a 10-ETF multi-asset set above their 200-day average (quarter steps), the rest in IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8619
    family = "breadth_scaled"
    description = "TQQQ weight = share of a 10-ETF multi-asset set above their 200-day average (quarter steps), the rest in IEF"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}
    overlays = []
