"""Backlog idea #8745 (breadth_regime). Generated from research/backlog.jsonl.

Hold QLD when more than 50% of a 10-ETF multi-asset set are above their 200-day average, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8745
    family = "breadth_regime"
    description = "Hold QLD when more than 50% of a 10-ETF multi-asset set are above their 200-day average, else SHY"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['SHY']}
    overlays = []
