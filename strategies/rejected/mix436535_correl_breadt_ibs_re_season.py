"""Backlog idea #436535 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp23_correlation_regime_432193; g_bscaled_multi_200_tqqq_ief; ix378212_ibs_reversion; sp23_seasonal_switch_432426.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436535
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp23_correlation_regime_432193; g_bscaled_multi_200_tqqq_ief; ix378212_ibs_reversion; sp23_seasonal_switch_432426."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "SPY", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT", "IEF", "TQQQ"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 30, 'lookback': 252, 'q': 0.99, 'trend': 105, 'freq': 'D'}, 'overlays': ['atr_filter'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'GLD', 'SPY'], 'params': {'risky': ['QQQ'], 'safe': ['GLD'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'GLD']}], 'risk_parity': False}
    overlays = []
