"""Backlog idea #521418 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_bscaled_multi_200_qld_ief; g_lead_lqd_63_tqqq_ief; sp25_absorption_regime_517338.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521418
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_bscaled_multi_200_qld_ief; g_lead_lqd_63_tqqq_ief; sp25_absorption_regime_517338."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "LQD", "TQQQ", "SMH"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'SMH'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 504, 'top': 1, 'fast': 15, 'slow': 504, 'enter': 0.5, 'exit': 0.0, 'risk_on': 'SMH', 'risk_off': 'cash', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': False}
    overlays = []
