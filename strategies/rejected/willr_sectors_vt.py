"""Backlog idea #717 (williams_r). Generated from research/backlog.jsonl.

Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 717
    family = "williams_r"
    description = "Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
