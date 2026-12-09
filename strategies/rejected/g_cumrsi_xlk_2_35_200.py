"""Backlog idea #3150 (cumulative_rsi). Generated from research/backlog.jsonl.

Buy XLK when the 2-day cumulative RSI(2) < 35, sell on RSI(2) > 65
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3150
    family = "cumulative_rsi"
    description = "Buy XLK when the 2-day cumulative RSI(2) < 35, sell on RSI(2) > 65"
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'days': 2, 'entry': 35, 'trend': 200}
    overlays = []
