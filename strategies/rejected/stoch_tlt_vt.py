"""Backlog idea #809 (stochastic_reversion). Generated from research/backlog.jsonl.

Buy when Stochastic %K(14) < 10, sell above 60 (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 809
    family = "stochastic_reversion"
    description = "Buy when Stochastic %K(14) < 10, sell above 60 (positions sized to 10% target volatility) on TLT."
    source = "Lane stochastic oscillator; Kaufman, 'Trading Systems and Methods'"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
