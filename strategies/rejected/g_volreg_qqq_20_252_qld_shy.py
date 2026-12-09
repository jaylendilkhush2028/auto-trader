"""Backlog idea #8470 (vol_regime). Generated from research/backlog.jsonl.

Hold QLD when QQQ's 20-day volatility is below its 252-day median, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8470
    family = "vol_regime"
    description = "Hold QLD when QQQ's 20-day volatility is below its 252-day median, else SHY"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "QLD", "SHY"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 20, 'long_n': 252, 'risk_on': ['QLD'], 'risk_off': ['SHY']}
    overlays = []
