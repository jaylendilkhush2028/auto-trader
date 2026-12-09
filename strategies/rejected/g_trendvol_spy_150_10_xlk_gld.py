"""Backlog idea #3629 (trend_and_vol). Generated from research/backlog.jsonl.

Hold XLK when SPY is above its 150-day average and 10-day volatility is calm (or price is near a 20-day high), else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3629
    family = "trend_and_vol"
    description = "Hold XLK when SPY is above its 150-day average and 10-day volatility is calm (or price is near a 20-day high), else GLD"
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 150, 'n': 10, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = []
