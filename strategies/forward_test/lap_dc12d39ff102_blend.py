"""Backlog idea #16726 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: evo9839_evo9707_g_lead_hyg_40_qqq_ief; g_ibs_qqq_0p2_0p7_10_0; evo9564_g_sbcorr_xlk_tlt_21_100; g_ratio_slv_gld_200_qqq_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16726
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: evo9839_evo9707_g_lead_hyg_40_qqq_ief; g_ibs_qqq_0p2_0p7_10_0; evo9564_g_sbcorr_xlk_tlt_21_100; g_ratio_slv_gld_200_qqq_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "XLK", "TLT", "SLV", "GLD"]
    trade_symbols = ["QQQ", "IEF", "XLK", "TLT", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 21, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SLV', 'GLD', 'QQQ'], 'params': {'num': 'SLV', 'den': 'GLD', 'n': 200, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
