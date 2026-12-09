"""Backlog idea #5153 (rsi_reversion). Generated from research/backlog.jsonl.

Buy QQQ when RSI(3) < 10, sell above 55 (only above the 200-day)
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5153
    family = "rsi_reversion"
    description = "Buy QQQ when RSI(3) < 10, sell above 55 (only above the 200-day)"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'n': 3, 'entry': 10, 'exit': 55, 'trend': 200}
    overlays = []
