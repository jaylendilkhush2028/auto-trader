"""Backlog idea #1032 (breadth_regime). Generated from research/backlog.jsonl.

Hold SPY when more than 50% of industries are above their 200-day average, else IEF on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1032
    family = "breadth_regime"
    description = "Hold SPY when more than 50% of industries are above their 200-day average, else IEF on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility)."
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = ['market_trend', 'crash_vol', 'vol_target']
