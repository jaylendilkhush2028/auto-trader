"""Backlog idea #216110 (trend_and_vol). Generated from research/backlog.jsonl.

Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: add overlay market_trend; trend 100 -> 80; GLD -> TLT.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216110
    family = "trend_and_vol"
    description = "Hold QQQ when SPY is above its 100-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: add overlay market_trend; trend 100 -> 80; GLD -> TLT."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 80, 'n': 30, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'long_n': 202}
    overlays = ['vol_target', 'market_trend']
