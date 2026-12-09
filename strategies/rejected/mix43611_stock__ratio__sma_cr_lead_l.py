"""Backlog idea #43611 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32941; g_ratio_xlf_xlu_50_tqqq_shy; g_cross_qld_100_200; sp1_lead_lag_23056.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43611
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32941; g_ratio_xlf_xlu_50_tqqq_shy; g_cross_qld_100_200; sp1_lead_lag_23056."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "UPRO", "SPY", "XLF", "XLU", "TQQQ", "SHY", "QLD", "HYG", "IEF", "GLD"]
    trade_symbols = ["QQQ", "TLT", "UPRO", "TQQQ", "SHY", "QLD", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'UPRO', 'SPY'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 20}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'UPRO']}, {'family': 'ratio_regime', 'symbols': ['XLF', 'XLU', 'TQQQ', 'SHY'], 'params': {'num': 'XLF', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_cross', 'symbols': ['QLD'], 'params': {'fast': 100, 'slow': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
