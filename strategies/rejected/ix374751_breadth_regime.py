"""Backlog idea #374751 (breadth_regime). Generated from research/backlog.jsonl.

Hold UPRO when more than 60% of a 10-ETF multi-asset set are above their 200-day average, else SHY | slight adjustment: threshold 0.6 -> 0.36; + crash vol exit.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374751
    family = "breadth_regime"
    description = "Hold UPRO when more than 60% of a 10-ETF multi-asset set are above their 200-day average, else SHY | slight adjustment: threshold 0.6 -> 0.36; + crash vol exit."
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "SHY"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.36, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}
    overlays = ['crash_vol']
