"""Backlog idea #3840 (vol_regime). Generated from research/backlog.jsonl.

Hold QQQ when SPY's 20-day volatility is below its 252-day median, else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3840
    family = "vol_regime"
    description = "Hold QQQ when SPY's 20-day volatility is below its 252-day median, else GLD"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'n': 20, 'long_n': 252, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = []
