"""Backlog idea #216089 (trend_and_vol). Generated from research/backlog.jsonl.

Hold QQQ when SPY is above its 200-day average and 40-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: long_n 252 -> 202; n 40 -> 32; long_n 202 -> 162.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216089
    family = "trend_and_vol"
    description = "Hold QQQ when SPY is above its 200-day average and 40-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: long_n 252 -> 202; n 40 -> 32; long_n 202 -> 162."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 32, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 162}
    overlays = ['crash_vol']
