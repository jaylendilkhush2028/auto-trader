"""Backlog idea #751 (turnaround_tuesday). Generated from research/backlog.jsonl.

Buy a down Monday close above the 200-day, sell Tuesday's close (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 751
    family = "turnaround_tuesday"
    description = "Buy a down Monday close above the 200-day, sell Tuesday's close (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Abraham & Ikenberry, 'The Individual Investor and the Weekend Effect' (JFQA 1994) https://doi.org/10.2307/2331130"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
