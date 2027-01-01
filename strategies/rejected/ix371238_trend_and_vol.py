"""Backlog idea #371238 (trend_and_vol). Generated from research/backlog.jsonl.

Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | slight adjustment: trend 100 -> 160; + atr filter exit.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371238
    family = "trend_and_vol"
    description = "Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | slight adjustment: trend 100 -> 160; + atr filter exit."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "GLD", "IEF", "SMH"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 160, 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'long_n': 202}
    overlays = ['crash_vol', 'atr_filter']
