"""Backlog idea #750 (weekly_low_reversion). Generated from research/backlog.jsonl.

Buy a close below last week's low above the 200-day, sell above the prior day's high (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 750
    family = "weekly_low_reversion"
    description = "Buy a close below last week's low above the 200-day, sell above the prior day's high (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Connors & Alvarez (2009): close below the prior week's low"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
