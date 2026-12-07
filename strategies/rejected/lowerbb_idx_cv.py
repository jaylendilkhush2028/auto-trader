"""Backlog idea #78 (lower_band_touch). Generated from research/backlog.jsonl.

Buy a close below the lower 20-day Bollinger band, sell at the middle band (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78
    family = "lower_band_touch"
    description = "Buy a close below the lower 20-day Bollinger band, sell at the middle band (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Bollinger (2001): close below the lower band"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['crash_vol']
