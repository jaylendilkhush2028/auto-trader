"""Backlog idea #372868 (vol_regime). Generated from research/backlog.jsonl.

Hold QQQ when SPY's 20-day volatility is below its 126-day median, else IEF | slight adjustment: n 20 -> 25.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372868
    family = "vol_regime"
    description = "Hold QQQ when SPY's 20-day volatility is below its 126-day median, else IEF | slight adjustment: n 20 -> 25."
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'n': 25, 'long_n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = []
