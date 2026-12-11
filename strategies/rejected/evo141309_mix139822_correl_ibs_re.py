"""Backlog idea #141309 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp5_correlation_regime_50229; sp7_ibs_reversion_71201 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141309
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp5_correlation_regime_50229; sp7_ibs_reversion_71201 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TQQQ", "SPY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 126, 'q': 0.693, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = ['market_trend']
