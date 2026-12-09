"""Backlog idea #5027 (rsi_reversion). Generated from research/backlog.jsonl.

Buy QQQ when RSI(2) < 15, sell above 55 (only above the 200-day)
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5027
    family = "rsi_reversion"
    description = "Buy QQQ when RSI(2) < 15, sell above 55 (only above the 200-day)"
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'n': 2, 'entry': 15, 'exit': 55, 'trend': 200}
    overlays = []
