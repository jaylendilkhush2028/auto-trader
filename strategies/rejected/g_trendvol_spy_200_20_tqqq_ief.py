"""Backlog idea #8516 (trend_and_vol). Generated from research/backlog.jsonl.

Hold TQQQ when SPY is above its 200-day average and 20-day volatility is calm (or price is near a 20-day high), else IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8516
    family = "trend_and_vol"
    description = "Hold TQQQ when SPY is above its 200-day average and 20-day volatility is calm (or price is near a 20-day high), else IEF"
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "TQQQ", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}
    overlays = []
