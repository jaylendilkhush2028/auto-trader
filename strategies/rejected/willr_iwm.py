"""Backlog idea #644 (williams_r). Generated from research/backlog.jsonl.

Buy when Williams %R(10) < -90 above the 200-day, sell above -30 on IWM.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 644
    family = "williams_r"
    description = "Buy when Williams %R(10) < -90 above the 200-day, sell above -30 on IWM."
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["IWM"]
    trade_symbols = []
    params = {}
    overlays = []
