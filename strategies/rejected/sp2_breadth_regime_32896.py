"""Backlog idea #32896 (breadth_regime). Generated from research/backlog.jsonl.

Hold QQQ when more than 50% of a 10-ETF multi-asset set are above their 200-day average, else IEF | sprint 2 (volatility_regime) variation: threshold 0.5 -> 0.25; threshold 0.25 -> 0.375; n 200 -> 160.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32896
    family = "breadth_regime"
    description = "Hold QQQ when more than 50% of a 10-ETF multi-asset set are above their 200-day average, else IEF | sprint 2 (volatility_regime) variation: threshold 0.5 -> 0.25; threshold 0.25 -> 0.375; n 200 -> 160."
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 160, 'threshold': 0.375, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
