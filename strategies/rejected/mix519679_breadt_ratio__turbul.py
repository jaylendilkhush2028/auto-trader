"""Backlog idea #519679 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_bscaled_multi_200_upro_ief; g_ratio_xly_xlp_50_tqqq_ief; sp24_turbulence_regime_498300.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519679
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_bscaled_multi_200_upro_ief; g_ratio_xly_xlp_50_tqqq_ief; sp24_turbulence_regime_498300."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "XLY", "XLP", "TQQQ", "HYG", "LQD"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "SPY", "XLP"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 252, 'smooth': 10, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'SPY', 'risk_off': 'XLP', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'XLP']}], 'risk_parity': True}
    overlays = []
