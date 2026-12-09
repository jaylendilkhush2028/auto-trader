"""Backlog idea #4557 (williams_r). Generated from research/backlog.jsonl.

Buy IWM when Williams %R(10) < -90, sell above -30
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4557
    family = "williams_r"
    description = "Buy IWM when Williams %R(10) < -90, sell above -30"
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'n': 10, 'entry': -90, 'trend': 200}
    overlays = []
