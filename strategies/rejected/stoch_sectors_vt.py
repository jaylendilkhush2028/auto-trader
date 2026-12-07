"""Backlog idea #718 (stochastic_reversion). Generated from research/backlog.jsonl.

Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 718
    family = "stochastic_reversion"
    description = "Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60 (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Lane stochastic oscillator; Kaufman, 'Trading Systems and Methods'"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
