"""Backlog idea #647 (lower_band_touch). Generated from research/backlog.jsonl.

Buy a close below the lower 20-day Bollinger band, sell at the middle band on IWM.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 647
    family = "lower_band_touch"
    description = "Buy a close below the lower 20-day Bollinger band, sell at the middle band on IWM."
    source = "Bollinger (2001): close below the lower band"
    symbols = ["IWM"]
    trade_symbols = []
    params = {}
    overlays = []
