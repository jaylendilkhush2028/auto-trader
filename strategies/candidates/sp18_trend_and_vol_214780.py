"""Backlog idea #216359 (trend_and_vol). Generated from research/backlog.jsonl.

Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; long_n 252 -> 315; trend 100 -> 200.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216359
    family = "trend_and_vol"
    description = "Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; long_n 252 -> 315; trend 100 -> 200."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "GLD", "QQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 315}
    overlays = []
