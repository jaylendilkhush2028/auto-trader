"""Backlog idea #159 (trend_and_vol). Generated from research/backlog.jsonl.

Hold SPY/QQQ when SPY is above its 200-day and volatility is calm (or price is near a 20-day high), else TLT/GLD on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 159
    family = "trend_and_vol"
    description = "Hold SPY/QQQ when SPY is above its 200-day and volatility is calm (or price is near a 20-day high), else TLT/GLD on ."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "TLT", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['SPY', 'QQQ'], 'risk_off': ['TLT', 'GLD']}
    overlays = []
