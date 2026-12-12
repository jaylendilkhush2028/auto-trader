"""Backlog idea #216339 (trend_and_vol). Generated from research/backlog.jsonl.

Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: add overlay crash_vol; long_n 252 -> 176.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216339
    family = "trend_and_vol"
    description = "Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: add overlay crash_vol; long_n 252 -> 176."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 16, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 176}
    overlays = ['vol_target', 'crash_vol']
