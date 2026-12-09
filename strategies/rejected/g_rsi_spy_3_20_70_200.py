"""Backlog idea #3936 (rsi_reversion). Generated from research/backlog.jsonl.

Buy SPY when RSI(3) < 20, sell above 70 (only above the 200-day)
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3936
    family = "rsi_reversion"
    description = "Buy SPY when RSI(3) < 20, sell above 70 (only above the 200-day)"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 3, 'entry': 20, 'exit': 70, 'trend': 200}
    overlays = []
