"""Backlog idea #216490 (trend_and_vol). Generated from research/backlog.jsonl.

Hold QQQ when SPY is above its 200-day average and 40-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: add overlay vol_target; GLD -> IEF.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216490
    family = "trend_and_vol"
    description = "Hold QQQ when SPY is above its 200-day average and 40-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: add overlay vol_target; GLD -> IEF."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['crash_vol', 'vol_target']
