"""Backlog idea #5536 (vol_regime). Generated from research/backlog.jsonl.

Hold XLK when QQQ's 20-day volatility is below its 126-day median, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5536
    family = "vol_regime"
    description = "Hold XLK when QQQ's 20-day volatility is below its 126-day median, else TLT"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "XLK", "TLT"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 20, 'long_n': 126, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
