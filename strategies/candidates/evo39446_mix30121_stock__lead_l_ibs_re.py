"""Backlog idea #39446 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto13909_stock_bond_corr_regime; evo9758_g_lead_hyg_40_qqq_tlt; evo9733_g_ibs_smh_0p1_0p7_10_0 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39446
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto13909_stock_bond_corr_regime; evo9758_g_lead_hyg_40_qqq_tlt; evo9733_g_ibs_smh_0p1_0p7_10_0 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "QLD", "HYG", "SMH"]
    trade_symbols = ["QLD", "TLT", "QQQ", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 42, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.05, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
