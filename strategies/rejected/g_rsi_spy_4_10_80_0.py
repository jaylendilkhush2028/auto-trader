"""Backlog idea #3080 (rsi_reversion). Generated from research/backlog.jsonl.

Buy SPY when RSI(4) < 10, sell above 80
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3080
    family = "rsi_reversion"
    description = "Buy SPY when RSI(4) < 10, sell above 80"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 4, 'entry': 10, 'exit': 80, 'trend': 0}
    overlays = []
