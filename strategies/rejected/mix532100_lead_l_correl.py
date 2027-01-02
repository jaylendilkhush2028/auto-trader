"""Backlog idea #532100 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp25_lead_lag_515132; auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 532100
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp25_lead_lag_515132; auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SMH", "SPY", "SHY", "UPRO", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SMH', 'SPY', 'SHY', 'UPRO', 'QLD'], 'params': {'leader': 'LQD', 'n': 151, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
