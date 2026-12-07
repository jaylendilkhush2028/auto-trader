"""Backlog idea #715 (down_streak). Generated from research/backlog.jsonl.

Buy after 3 straight down closes above the 200-day, sell on the first up close (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 715
    family = "down_streak"
    description = "Buy after 3 straight down closes above the 200-day, sell on the first up close (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Lo & MacKinlay (RFS 1990) short-horizon reversal; Connors consecutive-down-days rule https://doi.org/10.1093/rfs/3.2.175"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
