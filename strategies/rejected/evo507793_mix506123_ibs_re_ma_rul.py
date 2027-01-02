"""Backlog idea #507793 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix481785_ibs_reversion; sp24_ma_rule_495197 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507793
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix481785_ibs_reversion; sp24_ma_rule_495197 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SSO", "SPY"]
    trade_symbols = ["TQQQ", "SSO"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'ma_rule', 'symbols': ['SSO'], 'params': {'kind': 'sma', 'mode': 'cross', 'fast': 50, 'slow': 200, 'n': 30, 'k': 4}, 'overlays': ['atr_filter'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
