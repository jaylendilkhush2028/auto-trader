"""Backlog idea #652 (weekly_low_reversion). Generated from research/backlog.jsonl.

Buy a close below last week's low above the 200-day, sell above the prior day's high on IWM.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 652
    family = "weekly_low_reversion"
    description = "Buy a close below last week's low above the 200-day, sell above the prior day's high on IWM."
    source = "Connors & Alvarez (2009): close below the prior week's low"
    symbols = ["IWM"]
    trade_symbols = []
    params = {}
    overlays = []
