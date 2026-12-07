"""Backlog idea #726 (turnaround_tuesday). Generated from research/backlog.jsonl.

Buy a down Monday close above the 200-day, sell Tuesday's close (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 726
    family = "turnaround_tuesday"
    description = "Buy a down Monday close above the 200-day, sell Tuesday's close (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Abraham & Ikenberry, 'The Individual Investor and the Weekend Effect' (JFQA 1994) https://doi.org/10.2307/2331130"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
