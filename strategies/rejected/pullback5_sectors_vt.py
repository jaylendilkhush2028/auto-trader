"""Backlog idea #719 (pullback_in_trend). Generated from research/backlog.jsonl.

Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 719
    family = "pullback_in_trend"
    description = "Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Connors & Alvarez (2008): buy pullbacks above the 200-day"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
