"""Backlog idea #511276 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto490096_ibs_reversion; sp24_sma_switch_495817 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 511276
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto490096_ibs_reversion; sp24_sma_switch_495817 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "GLD", "XLY"]
    trade_symbols = ["TQQQ", "XLY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'XLY'], 'params': {'on': 'SPY', 'n': 105, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLY', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
