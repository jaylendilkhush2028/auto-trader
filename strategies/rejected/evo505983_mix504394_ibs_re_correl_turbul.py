"""Backlog idea #505983 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix432901_ibs_reversion; evo493733_auto486348_correlation_regime; sp24_turbulence_regime_497937 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 505983
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix432901_ibs_reversion; evo493733_auto486348_correlation_regime; sp24_turbulence_regime_497937 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "SPY", "IWM", "HYG", "LQD", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 13, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'QQQ'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 756, 'smooth': 21, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.55, 'risk_on': 'QQQ', 'risk_off': 'cash', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = ['market_trend']
