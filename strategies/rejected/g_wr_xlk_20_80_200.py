"""Backlog idea #3810 (williams_r). Generated from research/backlog.jsonl.

Buy XLK when Williams %R(20) < -80, sell above -30
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3810
    family = "williams_r"
    description = "Buy XLK when Williams %R(20) < -80, sell above -30"
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'n': 20, 'entry': -80, 'trend': 200}
    overlays = []
