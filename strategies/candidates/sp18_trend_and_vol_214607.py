"""Backlog idea #216186 (trend_and_vol). Generated from research/backlog.jsonl.

Hold QQQ when SPY is above its 200-day average and 40-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: n 40 -> 20; add overlay market_trend; QQQ -> SSO.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216186
    family = "trend_and_vol"
    description = "Hold QQQ when SPY is above its 200-day average and 40-day volatility is calm (or price is near a 20-day high), else GLD | sprint 18 (tactical_allocation) variation: n 40 -> 20; add overlay market_trend; QQQ -> SSO."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "QQQ", "GLD", "SSO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'market_trend']
