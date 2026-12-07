"""Backlog idea #83 (weekly_low_reversion). Generated from research/backlog.jsonl.

Buy a close below last week's low above the 200-day, sell above the prior day's high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83
    family = "weekly_low_reversion"
    description = "Buy a close below last week's low above the 200-day, sell above the prior day's high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Connors & Alvarez (2009): close below the prior week's low"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['crash_vol']
