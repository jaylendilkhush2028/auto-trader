"""Backlog idea #216214 (trend_and_vol). Generated from research/backlog.jsonl.

Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: QQQ -> DIA; trend 100 -> 70; GLD -> SHY.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216214
    family = "trend_and_vol"
    description = "Hold SPY when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: QQQ -> DIA; trend 100 -> 70; GLD -> SHY."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "GLD", "QQQ", "DIA", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 70, 'n': 25, 'risk_on': ['DIA'], 'risk_off': ['SHY']}
    overlays = ['crash_vol']
