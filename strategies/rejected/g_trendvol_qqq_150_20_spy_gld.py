"""Backlog idea #5603 (trend_and_vol). Generated from research/backlog.jsonl.

Hold SPY when QQQ is above its 150-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5603
    family = "trend_and_vol"
    description = "Hold SPY when QQQ is above its 150-day average and 20-day volatility is calm (or price is near a 20-day high), else GLD"
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "SPY", "GLD"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 150, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = []
