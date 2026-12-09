"""Backlog idea #3088 (vol_regime). Generated from research/backlog.jsonl.

Hold QQQ when SPY's 10-day volatility is below its 504-day median, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3088
    family = "vol_regime"
    description = "Hold QQQ when SPY's 10-day volatility is below its 504-day median, else SHY"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'n': 10, 'long_n': 504, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}
    overlays = []
