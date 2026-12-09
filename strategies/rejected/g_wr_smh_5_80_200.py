"""Backlog idea #4110 (williams_r). Generated from research/backlog.jsonl.

Buy SMH when Williams %R(5) < -80, sell above -30
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4110
    family = "williams_r"
    description = "Buy SMH when Williams %R(5) < -80, sell above -30"
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'n': 5, 'entry': -80, 'trend': 200}
    overlays = []
