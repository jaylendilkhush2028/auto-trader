"""Backlog idea #725 (weekly_low_reversion). Generated from research/backlog.jsonl.

Buy a close below last week's low above the 200-day, sell above the prior day's high (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 725
    family = "weekly_low_reversion"
    description = "Buy a close below last week's low above the 200-day, sell above the prior day's high (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Connors & Alvarez (2009): close below the prior week's low"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
