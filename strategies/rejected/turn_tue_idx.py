"""Backlog idea #194 (turnaround_tuesday). Generated from research/backlog.jsonl.

Buy a down Monday close above the 200-day, sell Tuesday's close on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 194
    family = "turnaround_tuesday"
    description = "Buy a down Monday close above the 200-day, sell Tuesday's close on SPY/QQQ/IWM/DIA."
    source = "Abraham & Ikenberry, 'The Individual Investor and the Weekend Effect' (JFQA 1994) https://doi.org/10.2307/2331130"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = []
