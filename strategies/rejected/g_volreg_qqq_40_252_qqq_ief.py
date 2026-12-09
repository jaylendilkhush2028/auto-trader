"""Backlog idea #5977 (vol_regime). Generated from research/backlog.jsonl.

Hold QQQ when QQQ's 40-day volatility is below its 252-day median, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5977
    family = "vol_regime"
    description = "Hold QQQ when QQQ's 40-day volatility is below its 252-day median, else IEF"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "IEF"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 40, 'long_n': 252, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = []
