"""Backlog idea #523178 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp25_absorption_regime_517386; evo505975_evo493729_auto486348_correlation_regime; g_bscaled_multi_200_tqqq_shy; g_ratio_smh_spy_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523178
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp25_absorption_regime_517386; evo505975_evo493729_auto486348_correlation_regime; g_bscaled_multi_200_tqqq_shy; g_ratio_smh_spy_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "XLP", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "EFA", "EEM", "VNQ", "DBC", "SHY", "SMH"]
    trade_symbols = ["SPY", "XLP", "TQQQ", "GLD", "SHY"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'n': 252, 'top': 1, 'fast': 10, 'slow': 126, 'enter': 0.75, 'exit': -1.0, 'risk_on': 'SPY', 'risk_off': 'XLP', 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'XLP']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
