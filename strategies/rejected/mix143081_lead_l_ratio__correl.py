"""Backlog idea #143081 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_23587; sp7_ratio_regime_72150; sp8_correlation_regime_91072.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 143081
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_23587; sp7_ratio_regime_72150; sp8_correlation_regime_91072."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "TQQQ", "TLT", "SPY", "IWM", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "QQQ", "GLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'TQQQ', 'TLT', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 375, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 298, 'q': 0.99, 'trend': 188, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
