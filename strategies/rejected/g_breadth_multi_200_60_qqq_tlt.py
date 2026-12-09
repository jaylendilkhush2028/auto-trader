"""Backlog idea #6078 (breadth_regime). Generated from research/backlog.jsonl.

Hold QQQ when more than 60% of a 10-ETF multi-asset set are above their 200-day average, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6078
    family = "breadth_regime"
    description = "Hold QQQ when more than 60% of a 10-ETF multi-asset set are above their 200-day average, else TLT"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.6, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = []
