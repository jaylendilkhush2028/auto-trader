"""Backlog idea #318 (vol_regime). Generated from research/backlog.jsonl.

Hold EFA when EFA's 20-day volatility is below its 1-year median, else IEF on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 318
    family = "vol_regime"
    description = "Hold EFA when EFA's 20-day volatility is below its 1-year median, else IEF on ."
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["EFA", "IEF"]
    trade_symbols = []
    params = {'on': 'EFA', 'risk_on': ['EFA'], 'risk_off': ['IEF']}
    overlays = []
