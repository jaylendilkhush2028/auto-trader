"""Backlog idea #8425 (vol_regime). Generated from research/backlog.jsonl.

Hold SSO when QQQ's 20-day volatility is below its 252-day median, else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8425
    family = "vol_regime"
    description = "Hold SSO when QQQ's 20-day volatility is below its 252-day median, else IEF"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "SSO", "IEF"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 20, 'long_n': 252, 'risk_on': ['SSO'], 'risk_off': ['IEF']}
    overlays = []
