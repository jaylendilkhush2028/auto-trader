"""Backlog idea #5934 (breadth_regime). Generated from research/backlog.jsonl.

Hold XLK when more than 70% of a 10-ETF multi-asset set are above their 100-day average, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5934
    family = "breadth_regime"
    description = "Hold XLK when more than 70% of a 10-ETF multi-asset set are above their 100-day average, else TLT"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK"]
    trade_symbols = ["XLK", "TLT"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.7, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
