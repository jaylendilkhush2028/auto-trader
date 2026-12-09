"""Backlog idea #6353 (breadth_regime). Generated from research/backlog.jsonl.

Hold XLK when more than 40% of 10 industry ETFs are above their 100-day average, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6353
    family = "breadth_regime"
    description = "Hold XLK when more than 40% of 10 industry ETFs are above their 100-day average, else IEF"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 100, 'threshold': 0.4, 'risk_on': ['XLK'], 'risk_off': ['IEF']}
    overlays = []
