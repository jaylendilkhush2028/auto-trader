"""Backlog idea #5842 (vol_regime). Generated from research/backlog.jsonl.

Hold SPY when QQQ's 40-day volatility is below its 126-day median, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5842
    family = "vol_regime"
    description = "Hold SPY when QQQ's 40-day volatility is below its 126-day median, else TLT"
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "SPY", "TLT"]
    trade_symbols = []
    params = {'on': 'QQQ', 'n': 40, 'long_n': 126, 'risk_on': ['SPY'], 'risk_off': ['TLT']}
    overlays = []
