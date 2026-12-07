"""Backlog idea #522 (nr7_breakout). Generated from research/backlog.jsonl.

Buy an NR7 inside day above the 200-day, sell on a close above the prior high (positions sized to 10% target volatility) on QQQ.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 522
    family = "nr7_breakout"
    description = "Buy an NR7 inside day above the 200-day, sell on a close above the prior high (positions sized to 10% target volatility) on QQQ."
    source = "Crabel, 'Day Trading with Short Term Price Patterns' (1990): NR7 inside day"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
