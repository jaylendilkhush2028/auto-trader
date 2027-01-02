"""Backlog idea #513140 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_50_tqqq_ief; auto486348_correlation_regime; g_bscaled_multi_200_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513140
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_50_tqqq_ief; auto486348_correlation_regime; g_bscaled_multi_200_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "GLD", "SPY", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "GLD", "QLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
