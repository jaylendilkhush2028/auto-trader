"""Backlog idea #352 (vol_regime). Generated from research/backlog.jsonl.

Hold GLD when GLD's 20-day volatility is below its 1-year median, else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 352
    family = "vol_regime"
    description = "Hold GLD when GLD's 20-day volatility is below its 1-year median, else SHY on ."
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'GLD', 'risk_on': ['GLD'], 'risk_off': ['SHY']}
    overlays = []
