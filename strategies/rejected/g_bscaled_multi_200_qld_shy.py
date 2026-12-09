"""Backlog idea #8583 (breadth_scaled). Generated from research/backlog.jsonl.

QLD weight = share of a 10-ETF multi-asset set above their 200-day average (quarter steps), the rest in SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8583
    family = "breadth_scaled"
    description = "QLD weight = share of a 10-ETF multi-asset set above their 200-day average (quarter steps), the rest in SHY"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'SHY'}
    overlays = []
