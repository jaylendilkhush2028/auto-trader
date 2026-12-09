"""Backlog idea #8501 (trend_and_vol). Generated from research/backlog.jsonl.

Hold UPRO when SPY is above its 200-day average and 20-day volatility is calm (or price is near a 20-day high), else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8501
    family = "trend_and_vol"
    description = "Hold UPRO when SPY is above its 200-day average and 20-day volatility is calm (or price is near a 20-day high), else SHY"
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["SPY", "UPRO", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}
    overlays = []
