"""Backlog idea #337 (vol_regime). Generated from research/backlog.jsonl.

Hold SPY/QQQ when SPY's 20-day volatility is below its 1-year median, else TLT/GLD on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 337
    family = "vol_regime"
    description = "Hold SPY/QQQ when SPY's 20-day volatility is below its 1-year median, else TLT/GLD on ."
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "TLT", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['SPY', 'QQQ'], 'risk_off': ['TLT', 'GLD']}
    overlays = []
