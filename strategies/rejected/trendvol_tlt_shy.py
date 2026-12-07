"""Backlog idea #163 (trend_and_vol). Generated from research/backlog.jsonl.

Hold TLT when TLT is above its 200-day and volatility is calm (or price is near a 20-day high), else SHY on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 163
    family = "trend_and_vol"
    description = "Hold TLT when TLT is above its 200-day and volatility is calm (or price is near a 20-day high), else SHY on ."
    source = "Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing https://www.nber.org/papers/w22208"
    symbols = ["TLT", "SHY"]
    trade_symbols = []
    params = {'on': 'TLT', 'risk_on': ['TLT'], 'risk_off': ['SHY']}
    overlays = []
