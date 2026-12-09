"""Backlog idea #5723 (vol_regime). Generated from research/backlog.jsonl.

Hold SPY when QQQ's 20-day volatility is below its 504-day median, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5723
    family = "vol_regime"
    description = "Hold SPY when QQQ's 20-day volatility is below its 504-day median, else SHY"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "SPY", "SHY"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 20, 'long_n': 504, 'risk_on': ['SPY'], 'risk_off': ['SHY']}
    overlays = []
