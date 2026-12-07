"""Backlog idea #56 (vol_regime). Generated from research/backlog.jsonl.

Hold SPY when SPY's 20-day volatility is below its 1-year median, else IEF on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 56
    family = "vol_regime"
    description = "Hold SPY when SPY's 20-day volatility is below its 1-year median, else IEF on ."
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["SPY", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['SPY'], 'risk_off': ['IEF']}
    overlays = []
