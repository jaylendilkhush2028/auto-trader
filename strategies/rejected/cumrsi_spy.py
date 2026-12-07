"""Backlog idea #375 (cumulative_rsi). Generated from research/backlog.jsonl.

Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 on SPY.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 375
    family = "cumulative_rsi"
    description = "Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 on SPY."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI"
    symbols = ["SPY"]
    trade_symbols = []
    params = {}
    overlays = []
