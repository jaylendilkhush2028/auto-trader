"""Backlog idea #744 (pullback_in_trend). Generated from research/backlog.jsonl.

Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 744
    family = "pullback_in_trend"
    description = "Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Connors & Alvarez (2008): buy pullbacks above the 200-day"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
