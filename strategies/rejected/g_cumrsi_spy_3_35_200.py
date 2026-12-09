"""Backlog idea #2409 (cumulative_rsi). Generated from research/backlog.jsonl.

Buy SPY when the 3-day cumulative RSI(2) < 35, sell on RSI(2) > 65
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2409
    family = "cumulative_rsi"
    description = "Buy SPY when the 3-day cumulative RSI(2) < 35, sell on RSI(2) > 65"
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'days': 3, 'entry': 35, 'trend': 200}
    overlays = []
