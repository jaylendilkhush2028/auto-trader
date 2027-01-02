"""Backlog idea #521458 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_63_tqqq_shy; sp24_turbulence_regime_498269; g_breadth_multi_200_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521458
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_63_tqqq_shy; sp24_turbulence_regime_498269; g_breadth_multi_200_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "IEF", "QQQ", "IWM", "VNQ"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'IEF'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 252, 'smooth': 42, 'rank_n': 756, 'off_q': 0.9, 'on_q': 0.8, 'risk_on': 'SPY', 'risk_off': 'IEF', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
