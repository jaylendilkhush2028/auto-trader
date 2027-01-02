"""Backlog idea #530208 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp25_ratio_regime_514841; sp25_lead_lag_514676; evo505976_evo493729_auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530208
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp25_ratio_regime_514841; sp25_lead_lag_514676; evo505976_evo493729_auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "XLK", "TLT", "SHY", "SSO", "UPRO", "IEF", "SPY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "QQQ", "TQQQ", "GLD"]
    trade_symbols = ["SSO", "SHY", "TLT", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'TLT', 'SHY', 'SSO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY', 'TLT', 'SSO'], 'params': {'leader': 'XLU', 'n': 32, 'risk_on': ['SSO'], 'risk_off': ['TLT'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
