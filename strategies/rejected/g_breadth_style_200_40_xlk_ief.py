"""Backlog idea #6883 (breadth_regime). Generated from research/backlog.jsonl.

Hold XLK when more than 40% of US style ETFs (value/growth/size) are above their 200-day average, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6883
    family = "breadth_regime"
    description = "Hold XLK when more than 40% of US style ETFs (value/growth/size) are above their 200-day average, else IEF"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "XLK", "IEF"]
    trade_symbols = ["XLK", "IEF"]
    params = {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.4, 'risk_on': ['XLK'], 'risk_off': ['IEF']}
    overlays = []
