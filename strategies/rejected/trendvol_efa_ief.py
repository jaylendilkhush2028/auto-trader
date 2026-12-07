"""Backlog idea #151 (trend_and_vol). Generated from research/backlog.jsonl.

Hold EFA when EFA is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 151
    family = "trend_and_vol"
    description = "Hold EFA when EFA is above its 200-day and volatility is calm (or price is near a 20-day high), else IEF on ."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["EFA", "IEF"]
    trade_symbols = []
    params = {'on': 'EFA', 'risk_on': ['EFA'], 'risk_off': ['IEF']}
    overlays = []
