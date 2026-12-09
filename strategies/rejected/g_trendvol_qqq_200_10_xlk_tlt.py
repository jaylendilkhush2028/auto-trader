"""Backlog idea #5915 (trend_and_vol). Generated from research/backlog.jsonl.

Hold XLK when QQQ is above its 200-day average and 10-day volatility is calm (or price is near a 20-day high), else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5915
    family = "trend_and_vol"
    description = "Hold XLK when QQQ is above its 200-day average and 10-day volatility is calm (or price is near a 20-day high), else TLT"
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["QQQ", "XLK", "TLT"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 200, 'n': 10, 'risk_on': ['XLK'], 'risk_off': ['TLT']}
    overlays = []
