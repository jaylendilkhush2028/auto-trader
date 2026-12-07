"""Backlog idea #816 (weekly_low_reversion). Generated from research/backlog.jsonl.

Buy a close below last week's low, sell above the prior day's high (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 816
    family = "weekly_low_reversion"
    description = "Buy a close below last week's low, sell above the prior day's high (positions sized to 10% target volatility) on TLT."
    source = "Connors & Alvarez (2009): close below the prior week's low"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
