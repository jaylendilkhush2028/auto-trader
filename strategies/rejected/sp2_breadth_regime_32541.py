"""Backlog idea #32541 (breadth_regime). Generated from research/backlog.jsonl.

Hold SPY when more than 50% of industries are above their 200-day average, else IEF on  | sprint 2 (volatility_regime) variation: SPY -> SSO; n 300 -> 240.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32541
    family = "breadth_regime"
    description = "Hold SPY when more than 50% of industries are above their 200-day average, else IEF on  | sprint 2 (volatility_regime) variation: SPY -> SSO; n 300 -> 240."
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "SSO"]
    trade_symbols = ["SSO", "GLD"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 240, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'market_trend']
