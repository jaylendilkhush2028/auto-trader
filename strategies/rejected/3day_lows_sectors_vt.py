"""Backlog idea #714 (three_day_lows). Generated from research/backlog.jsonl.

Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 714
    family = "three_day_lows"
    description = "Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): 3-day high/low method"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
