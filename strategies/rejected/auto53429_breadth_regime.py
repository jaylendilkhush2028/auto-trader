"""Backlog idea #53429 (breadth_regime). Generated from research/backlog.jsonl.

Hold TQQQ when more than 50% of 10 industry ETFs are above their 200-day average, else IEF | variation: IEF -> SHY.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53429
    family = "breadth_regime"
    description = "Hold TQQQ when more than 50% of 10 industry ETFs are above their 200-day average, else IEF | variation: IEF -> SHY."
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
