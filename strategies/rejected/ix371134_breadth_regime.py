"""Backlog idea #371134 (breadth_regime). Generated from research/backlog.jsonl.

Hold UPRO when more than 60% of US style ETFs (value/growth/size) are above their 200-day average, else IEF | slight adjustment: threshold 0.6 -> 0.96; + atr filter exit.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371134
    family = "breadth_regime"
    description = "Hold UPRO when more than 60% of US style ETFs (value/growth/size) are above their 200-day average, else IEF | slight adjustment: threshold 0.6 -> 0.96; + atr filter exit."
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "UPRO", "IEF"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.96, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}
    overlays = ['atr_filter']
