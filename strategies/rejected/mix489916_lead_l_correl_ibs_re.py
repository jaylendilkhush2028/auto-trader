"""Backlog idea #489916 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto486137_lead_lag; ix420521_correlation_regime; ix481785_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 489916
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto486137_lead_lag; ix420521_correlation_regime; ix481785_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "SHY", "SPY", "SSO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "UPRO", "IEF"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY', 'SPY', 'SSO'], 'params': {'leader': 'HYG', 'n': 44, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'UPRO', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 17, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
