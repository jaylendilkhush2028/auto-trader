"""Backlog idea #5664 (rsi_reversion). Generated from research/backlog.jsonl.

Buy XLK when RSI(3) < 15, sell above 80
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5664
    family = "rsi_reversion"
    description = "Buy XLK when RSI(3) < 15, sell above 80"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'n': 3, 'entry': 15, 'exit': 80, 'trend': 0}
    overlays = []
