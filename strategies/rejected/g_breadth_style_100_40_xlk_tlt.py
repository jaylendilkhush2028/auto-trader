"""Backlog idea #6768 (breadth_regime). Generated from research/backlog.jsonl.

Hold XLK when more than 40% of US style ETFs (value/growth/size) are above their 100-day average, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6768
    family = "breadth_regime"
    description = "Hold XLK when more than 40% of US style ETFs (value/growth/size) are above their 100-day average, else TLT"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 100, 'threshold': 0.4, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
