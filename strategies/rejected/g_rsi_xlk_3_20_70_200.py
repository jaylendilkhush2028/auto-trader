"""Backlog idea #6037 (rsi_reversion). Generated from research/backlog.jsonl.

Buy XLK when RSI(3) < 20, sell above 70 (only above the 200-day)
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6037
    family = "rsi_reversion"
    description = "Buy XLK when RSI(3) < 20, sell above 70 (only above the 200-day)"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'n': 3, 'entry': 20, 'exit': 70, 'trend': 200}
    overlays = []
