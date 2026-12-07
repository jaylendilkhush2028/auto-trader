"""Backlog idea #745 (lower_band_touch). Generated from research/backlog.jsonl.

Buy a close below the lower 20-day Bollinger band, sell at the middle band (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 745
    family = "lower_band_touch"
    description = "Buy a close below the lower 20-day Bollinger band, sell at the middle band (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Bollinger (2001): close below the lower band"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
