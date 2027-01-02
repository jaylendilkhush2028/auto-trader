"""Backlog idea #507736 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp10_ibs_reversion_115959; sp24_turbulence_regime_498016; sp24_sma_switch_495139; ix429360_correlation_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507736
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp10_ibs_reversion_115959; sp24_turbulence_regime_498016; sp24_sma_switch_495139; ix429360_correlation_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "IWM", "HYG", "LQD", "TLT", "SSO", "XLP", "QQQ", "SHY", "XLK", "QLD", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = ["TQQQ", "SSO", "XLP", "SHY", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'SSO', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 252, 'smooth': 42, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.5, 'risk_on': 'SSO', 'risk_off': 'XLP', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SSO', 'XLP']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'SHY', 'XLK', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['market_trend']
