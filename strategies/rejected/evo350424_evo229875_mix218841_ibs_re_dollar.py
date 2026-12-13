"""Backlog idea #350424 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp7_ibs_reversion_70696; sp14_dollar_cycle_regime_169344 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 350424
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp7_ibs_reversion_70696; sp14_dollar_cycle_regime_169344 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "UUP", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.25, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'TQQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 189, 'signal': 'pct', 'thr': 0.2, 'ma': 150, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol', 'market_trend']
