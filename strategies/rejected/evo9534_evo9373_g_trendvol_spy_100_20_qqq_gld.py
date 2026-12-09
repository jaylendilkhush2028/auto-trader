"""Backlog idea #9534 (trend_and_vol). Generated from research/backlog.jsonl.

Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9534
    family = "trend_and_vol"
    description = "Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | mutation: add overlay (sized to 10% target volatility) | mutation: tighter 7% vol target."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = [['vol_target', {'target': 0.07}]]
