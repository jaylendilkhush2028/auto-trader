"""Backlog idea #2259 (rsi_reversion). Generated from research/backlog.jsonl.

Buy SPY when RSI(2) < 15, sell above 55
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2259
    family = "rsi_reversion"
    description = "Buy SPY when RSI(2) < 15, sell above 55"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 2, 'entry': 15, 'exit': 55, 'trend': 0}
    overlays = []
