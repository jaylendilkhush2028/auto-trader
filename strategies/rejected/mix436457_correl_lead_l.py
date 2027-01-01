"""Backlog idea #436457 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp23_correlation_regime_432187; ix376516_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436457
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp23_correlation_regime_432187; ix376516_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "QLD", "LQD", "TLT", "SHY", "SSO", "TQQQ", "GLD"]
    trade_symbols = ["QLD", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 8, 'lookback': 353, 'q': 0.7, 'trend': 225, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SSO', 'TQQQ', 'GLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
