"""Backlog idea #345 (vol_regime). Generated from research/backlog.jsonl.

Hold TLT when TLT's 20-day volatility is below its 1-year median, else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 345
    family = "vol_regime"
    description = "Hold TLT when TLT's 20-day volatility is below its 1-year median, else SHY on ."
    source = "Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018) https://www.nber.org/papers/w22208"
    symbols = ["TLT", "SHY"]
    trade_symbols = []
    params = {'on': 'TLT', 'risk_on': ['TLT'], 'risk_off': ['SHY']}
    overlays = []
