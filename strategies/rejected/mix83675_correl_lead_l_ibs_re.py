"""Backlog idea #83675 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57502_correlation_regime; sp4_lead_lag_44056; sp1_ibs_reversion_18653.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83675
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57502_correlation_regime; sp4_lead_lag_44056; sp1_ibs_reversion_18653."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "QLD", "GLD", "TQQQ", "HYG", "SSO"]
    trade_symbols = ["TQQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'SPY', 'QLD', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 202, 'q': 0.7, 'trend': 100, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'GLD', 'SSO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 42, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
