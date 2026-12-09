"""Backlog idea #29912 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_40_xlk_ief; g_trendvol_spy_100_20_spy_gld; evo9733_g_ibs_smh_0p1_0p7_10_0; evo9699_evo9463_evo9321_g_sbcorr_qqq_tlt_21_100.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29912
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_40_xlk_ief; g_trendvol_spy_100_20_spy_gld; evo9733_g_ibs_smh_0p1_0p7_10_0; evo9699_evo9463_evo9321_g_sbcorr_qqq_tlt_21_100."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "GLD", "SMH", "QQQ", "TLT"]
    trade_symbols = ["XLK", "IEF", "SPY", "GLD", "SMH", "QQQ", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.05, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 8, 'trend': 100}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
