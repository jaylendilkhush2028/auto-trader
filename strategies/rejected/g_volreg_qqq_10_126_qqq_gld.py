"""Backlog idea #5031 (vol_regime). Generated from research/backlog.jsonl.

Hold QQQ when QQQ's 10-day volatility is below its 126-day median, else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5031
    family = "vol_regime"
    description = "Hold QQQ when QQQ's 10-day volatility is below its 126-day median, else GLD"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 10, 'long_n': 126, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = []
