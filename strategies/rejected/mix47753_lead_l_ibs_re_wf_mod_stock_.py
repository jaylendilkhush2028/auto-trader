"""Backlog idea #47753 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_40_xlk_ief; sp1_ibs_reversion_21027; sp1_wf_model_25993; sp2_stock_bond_corr_regime_32598.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47753
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_40_xlk_ief; sp1_ibs_reversion_21027; sp1_wf_model_25993; sp2_stock_bond_corr_regime_32598."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "UPRO", "SMH", "QQQ", "TLT", "SPY", "QLD"]
    trade_symbols = ["XLK", "IEF", "UPRO", "SMH", "QLD", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'thr': 0.44, 'refit': 252}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': False}
    overlays = []
