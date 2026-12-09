"""Backlog idea #8427 (breadth_regime). Generated from research/backlog.jsonl.

Hold SSO when more than 60% of the 9 SPDR sectors are above their 200-day average, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8427
    family = "breadth_regime"
    description = "Hold SSO when more than 60% of the 9 SPDR sectors are above their 200-day average, else IEF"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF"]
    trade_symbols = ["SSO", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'n': 200, 'threshold': 0.6, 'risk_on': ['SSO'], 'risk_off': ['IEF']}
    overlays = []
