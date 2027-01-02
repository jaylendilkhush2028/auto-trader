"""Backlog idea #519641 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_sma_qld_250_w; g_breadth_multi_200_50_tqqq_shy; sp24_turbulence_regime_498271; g_ratio_xly_xlp_200_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519641
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_sma_qld_250_w; g_breadth_multi_200_50_tqqq_shy; sp24_turbulence_regime_498271; g_ratio_xly_xlp_200_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "SHY", "HYG", "LQD", "XLP", "XLY"]
    trade_symbols = ["QLD", "TQQQ", "SHY", "XLP", "IEF"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'TQQQ', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 756, 'smooth': 10, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'TQQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': ['vol_target'], 'trade_symbols': ['TQQQ', 'XLP']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
