"""Backlog idea #80070 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_bscaled_style_200_tqqq_shy; g_lead_lqd_63_tqqq_ief; sp6_amihud_regime_68525; sp2_stock_bond_corr_regime_34196.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80070
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_bscaled_style_200_tqqq_shy; g_lead_lqd_63_tqqq_ief; sp6_amihud_regime_68525; sp2_stock_bond_corr_regime_34196."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "SHY", "LQD", "IEF", "QQQ", "XLK", "TLT", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "IEF", "XLK", "TLT", "GLD", "SMH"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY', 'QQQ', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 63, 'lookback': 252, 'q': 0.525, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'GLD', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 5, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
