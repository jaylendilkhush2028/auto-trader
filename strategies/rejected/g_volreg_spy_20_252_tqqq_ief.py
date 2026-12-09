"""Backlog idea #8393 (vol_regime). Generated from research/backlog.jsonl.

Hold TQQQ when SPY's 20-day volatility is below its 252-day median, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8393
    family = "vol_regime"
    description = "Hold TQQQ when SPY's 20-day volatility is below its 252-day median, else IEF"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["SPY", "TQQQ", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'n': 20, 'long_n': 252, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}
    overlays = []
