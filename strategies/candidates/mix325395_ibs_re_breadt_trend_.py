"""Backlog idea #325395 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; g_bscaled_multi_200_qld_ief; sp18_trend_and_vol_214164.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325395
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; g_bscaled_multi_200_qld_ief; sp18_trend_and_vol_214164."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "SSO"]
    trade_symbols = ["TQQQ", "QLD", "IEF", "SPY", "QQQ", "GLD", "SSO"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'SSO'], 'params': {'on': 'SPY', 'trend': 70, 'n': 30, 'risk_on': ['SSO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
