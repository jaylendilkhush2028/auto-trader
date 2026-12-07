"""Backlog idea #808 (williams_r). Generated from research/backlog.jsonl.

Buy when Williams %R(10) < -90, sell above -30 (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 808
    family = "williams_r"
    description = "Buy when Williams %R(10) < -90, sell above -30 (positions sized to 10% target volatility) on TLT."
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
