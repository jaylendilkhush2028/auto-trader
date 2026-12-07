"""Backlog idea #82 (nr7_breakout). Generated from research/backlog.jsonl.

Buy an NR7 inside day above the 200-day, sell on a close above the prior high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 82
    family = "nr7_breakout"
    description = "Buy an NR7 inside day above the 200-day, sell on a close above the prior high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Crabel, 'Day Trading with Short Term Price Patterns' (1990): NR7 inside day"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['crash_vol']
