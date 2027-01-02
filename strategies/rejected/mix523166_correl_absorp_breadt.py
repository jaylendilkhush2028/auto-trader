"""Backlog idea #523166 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto486348_correlation_regime; sp25_absorption_regime_517512; g_breadth_multi_200_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523166
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto486348_correlation_regime; sp25_absorption_regime_517512; g_breadth_multi_200_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "SPY", "IWM", "HYG", "LQD", "TLT", "EFA", "EEM", "VNQ", "DBC", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "XLU", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'QQQ', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'n': 126, 'top': 1, 'fast': 15, 'slow': 504, 'enter': 1.0, 'exit': 0.5, 'risk_on': 'QQQ', 'risk_off': 'XLU', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLU']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
