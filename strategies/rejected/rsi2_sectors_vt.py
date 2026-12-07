"""Backlog idea #709 (rsi_reversion). Generated from research/backlog.jsonl.

Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 709
    family = "rsi_reversion"
    description = "Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
