"""Backlog idea #688 (gap_down_reversion). Generated from research/backlog.jsonl.

Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high (positions sized to 10% target volatility) on IWM.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 688
    family = "gap_down_reversion"
    description = "Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high (positions sized to 10% target volatility) on IWM."
    source = "Caporale & Plastun, 'Price gaps: another market anomaly?' (2017) https://doi.org/10.1080/10293523.2017.1333563"
    symbols = ["IWM"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
