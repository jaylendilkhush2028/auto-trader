"""Backlog idea #9383 (trend_and_vol). Generated from research/backlog.jsonl.

Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | mutation: add overlay (sized to 10% target volatility).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9383
    family = "trend_and_vol"
    description = "Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | mutation: add overlay (sized to 10% target volatility)."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = ['vol_target']
