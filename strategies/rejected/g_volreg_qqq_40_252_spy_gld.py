"""Backlog idea #5968 (vol_regime). Generated from research/backlog.jsonl.

Hold SPY when QQQ's 40-day volatility is below its 252-day median, else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5968
    family = "vol_regime"
    description = "Hold SPY when QQQ's 40-day volatility is below its 252-day median, else GLD"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "SPY", "GLD"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 40, 'long_n': 252, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = []
