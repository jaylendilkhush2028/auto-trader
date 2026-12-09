"""Backlog idea #2703 (cumulative_rsi). Generated from research/backlog.jsonl.

Buy QQQ when the 2-day cumulative RSI(2) < 25, sell on RSI(2) > 65
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2703
    family = "cumulative_rsi"
    description = "Buy QQQ when the 2-day cumulative RSI(2) < 25, sell on RSI(2) > 65"
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'days': 2, 'entry': 25, 'trend': 200}
    overlays = []
