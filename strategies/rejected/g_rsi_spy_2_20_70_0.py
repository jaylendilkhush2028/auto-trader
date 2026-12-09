"""Backlog idea #2407 (rsi_reversion). Generated from research/backlog.jsonl.

Buy SPY when RSI(2) < 20, sell above 70
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2407
    family = "rsi_reversion"
    description = "Buy SPY when RSI(2) < 20, sell above 70"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 2, 'entry': 20, 'exit': 70, 'trend': 0}
    overlays = []
