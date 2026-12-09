"""Backlog idea #5411 (breadth_regime). Generated from research/backlog.jsonl.

Hold XLK when more than 70% of 18 country ETFs are above their 200-day average, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5411
    family = "breadth_regime"
    description = "Hold XLK when more than 70% of 18 country ETFs are above their 200-day average, else IEF"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.7, 'risk_on': ['XLK'], 'risk_off': ['IEF']}
    overlays = []
