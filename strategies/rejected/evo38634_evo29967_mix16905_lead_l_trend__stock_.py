"""Backlog idea #38634 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: c5_ov_scale_in_g_lead_hyg_40_spy_ief; g_trendvol_spy_200_40_qqq_gld; evo9910_evo9801_evo9564_g_sbcorr_xlk_tlt_21_100 | mutation: blend with sp1_ibs_reversion_19920 (equal weight) | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38634
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: c5_ov_scale_in_g_lead_hyg_40_spy_ief; g_trendvol_spy_200_40_qqq_gld; evo9910_evo9801_evo9564_g_sbcorr_xlk_tlt_21_100 | mutation: blend with sp1_ibs_reversion_19920 (equal weight) | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "SPY", "IEF", "QQQ", "GLD", "XLK", "TLT"]
    trade_symbols = ["SPY", "IEF", "QQQ", "GLD", "XLK", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['scale_in'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
