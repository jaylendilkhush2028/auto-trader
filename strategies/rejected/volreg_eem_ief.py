"""Backlog idea #328 (vol_regime). Generated from research/backlog.jsonl.

Hold EEM when EEM's 20-day volatility is below its 1-year median, else IEF on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 328
    family = "vol_regime"
    description = "Hold EEM when EEM's 20-day volatility is below its 1-year median, else IEF on ."
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["EEM", "IEF"]
    trade_symbols = []
    params = {'on': 'EEM', 'risk_on': ['EEM'], 'risk_off': ['IEF']}
    overlays = []
