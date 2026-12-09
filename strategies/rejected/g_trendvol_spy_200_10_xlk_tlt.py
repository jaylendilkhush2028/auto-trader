"""Backlog idea #4457 (trend_and_vol). Generated from research/backlog.jsonl.

Hold XLK when SPY is above its 200-day average and 10-day volatility is calm (or price is near a 20-day high), else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4457
    family = "trend_and_vol"
    description = "Hold XLK when SPY is above its 200-day average and 10-day volatility is calm (or price is near a 20-day high), else TLT"
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "XLK", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 10, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
