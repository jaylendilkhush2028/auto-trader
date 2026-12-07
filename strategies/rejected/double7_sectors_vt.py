"""Backlog idea #713 (double_seven). Generated from research/backlog.jsonl.

Buy a 7-day closing low above the 200-day, sell at a 7-day closing high (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 713
    family = "double_seven"
    description = "Buy a 7-day closing low above the 200-day, sell at a 7-day closing high (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008): Double 7s"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
