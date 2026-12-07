"""Backlog idea #636 (rsi_reversion). Generated from research/backlog.jsonl.

Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 on IWM.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 636
    family = "rsi_reversion"
    description = "Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 on IWM."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["IWM"]
    trade_symbols = []
    params = {}
    overlays = []
