"""Backlog idea #5923 (vol_regime). Generated from research/backlog.jsonl.

Hold XLK when QQQ's 40-day volatility is below its 126-day median, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5923
    family = "vol_regime"
    description = "Hold XLK when QQQ's 40-day volatility is below its 126-day median, else SHY"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "XLK", "SHY"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 40, 'long_n': 126, 'risk_on': ['XLK'], 'risk_off': ['SHY']}
    overlays = []
