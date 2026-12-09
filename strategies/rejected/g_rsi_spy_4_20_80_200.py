"""Backlog idea #4251 (rsi_reversion). Generated from research/backlog.jsonl.

Buy SPY when RSI(4) < 20, sell above 80 (only above the 200-day)
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4251
    family = "rsi_reversion"
    description = "Buy SPY when RSI(4) < 20, sell above 80 (only above the 200-day)"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 4, 'entry': 20, 'exit': 80, 'trend': 200}
    overlays = []
