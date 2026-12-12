"""Backlog idea #216326 (trend_and_vol). Generated from research/backlog.jsonl.

Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: GLD -> SHY; QQQ -> XLY; long_n 252 -> 378.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216326
    family = "trend_and_vol"
    description = "Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: GLD -> SHY; QQQ -> XLY; long_n 252 -> 378."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD", "SHY", "XLY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 16, 'risk_on': ['XLY'], 'risk_off': ['SHY'], 'long_n': 378}
    overlays = ['vol_target']
