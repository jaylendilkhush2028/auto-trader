"""Backlog idea #530214 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp25_lead_lag_514766; sp25_ratio_regime_514918; ix429360_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530214
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp25_lead_lag_514766; sp25_ratio_regime_514918; ix429360_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "TLT", "XLI", "XLU", "UPRO", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 41, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'UPRO', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
