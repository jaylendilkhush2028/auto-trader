"""Backlog idea #720 (lower_band_touch). Generated from research/backlog.jsonl.

Buy a close below the lower 20-day Bollinger band, sell at the middle band (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 720
    family = "lower_band_touch"
    description = "Buy a close below the lower 20-day Bollinger band, sell at the middle band (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Bollinger (2001): close below the lower band"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
