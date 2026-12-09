"""Backlog idea #45800 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp3_seasonal_switch_42702; sp1_ibs_reversion_19927; auto14241_breadth_regime; sp1_ratio_regime_23032.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45800
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp3_seasonal_switch_42702; sp1_ibs_reversion_19927; auto14241_breadth_regime; sp1_ratio_regime_23032."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IEF", "TLT", "QLD", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "TQQQ", "SHY", "GLD", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "IEF", "TLT", "QLD", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'seasonal_switch', 'symbols': ['SPY', 'IEF', 'TLT'], 'params': {'risky': ['SPY'], 'safe': ['TLT'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.6, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'TQQQ', 'SHY', 'GLD'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
