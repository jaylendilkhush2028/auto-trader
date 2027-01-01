"""Backlog idea #376390 (rsi_reversion). Generated from research/backlog.jsonl.

Buy SMH when RSI(2) < 15, sell above 70 | slight adjustment: market SMH -> TQQQ.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376390
    family = "rsi_reversion"
    description = "Buy SMH when RSI(2) < 15, sell above 70 | slight adjustment: market SMH -> TQQQ."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'n': 2, 'entry': 15, 'exit': 70, 'trend': 0}
    overlays = []
