"""Backlog idea #712 (pctb_reversion). Generated from research/backlog.jsonl.

Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 712
    family = "pctb_reversion"
    description = "Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): %b strategy"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
