"""Backlog idea #515 (williams_r). Generated from research/backlog.jsonl.

Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on QQQ.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515
    family = "williams_r"
    description = "Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on QQQ."
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
