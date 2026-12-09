"""Backlog idea #6252 (rsi_reversion). Generated from research/backlog.jsonl.

Buy SMH when RSI(3) < 5, sell above 70
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6252
    family = "rsi_reversion"
    description = "Buy SMH when RSI(3) < 5, sell above 70"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'n': 3, 'entry': 5, 'exit': 70, 'trend': 0}
    overlays = []
