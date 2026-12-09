"""Backlog idea #5381 (vol_regime). Generated from research/backlog.jsonl.

Hold XLK when QQQ's 10-day volatility is below its 504-day median, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5381
    family = "vol_regime"
    description = "Hold XLK when QQQ's 10-day volatility is below its 504-day median, else IEF"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "XLK", "IEF"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 10, 'long_n': 504, 'risk_on': ['XLK'], 'risk_off': ['IEF']}
    overlays = []
