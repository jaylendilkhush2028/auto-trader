"""Backlog idea #800 (rsi_reversion). Generated from research/backlog.jsonl.

Buy when RSI(2) < 10, sell when RSI(2) > 70 (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 800
    family = "rsi_reversion"
    description = "Buy when RSI(2) < 10, sell when RSI(2) > 70 (positions sized to 10% target volatility) on TLT."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
