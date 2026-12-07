"""Backlog idea #743 (stochastic_reversion). Generated from research/backlog.jsonl.

Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 743
    family = "stochastic_reversion"
    description = "Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Lane stochastic oscillator; Kaufman, 'Trading Systems and Methods'"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
