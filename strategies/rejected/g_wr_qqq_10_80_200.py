"""Backlog idea #3186 (williams_r). Generated from research/backlog.jsonl.

Buy QQQ when Williams %R(10) < -80, sell above -30
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3186
    family = "williams_r"
    description = "Buy QQQ when Williams %R(10) < -80, sell above -30"
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'n': 10, 'entry': -80, 'trend': 200}
    overlays = []
