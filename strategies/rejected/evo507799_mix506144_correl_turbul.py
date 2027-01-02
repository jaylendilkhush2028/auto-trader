"""Backlog idea #507799 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix429360_correlation_regime; sp24_turbulence_regime_498009 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507799
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix429360_correlation_regime; sp24_turbulence_regime_498009 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SPY", "IWM", "HYG", "LQD", "TLT"]
    trade_symbols = ["TQQQ", "IEF", "XLP"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'TQQQ', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 756, 'smooth': 10, 'rank_n': 252, 'off_q': 0.8, 'on_q': 0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLP', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLP']}], 'risk_parity': False}
    overlays = ['market_trend']
