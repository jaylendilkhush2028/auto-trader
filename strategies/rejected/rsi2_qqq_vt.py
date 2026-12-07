"""Backlog idea #507 (rsi_reversion). Generated from research/backlog.jsonl.

Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on QQQ.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507
    family = "rsi_reversion"
    description = "Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on QQQ."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
