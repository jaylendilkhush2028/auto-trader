"""Backlog idea #375410 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; auto57239_correlation_regime; sp21_sma_switch_307719.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 375410
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; auto57239_correlation_regime; sp21_sma_switch_307719."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "SHY", "QQQ", "SMH", "SSO"]
    trade_symbols = ["TQQQ", "GLD", "SSO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY', 'SMH', 'SSO'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
