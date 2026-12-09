"""Backlog idea #30081 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_19815; sp1_lead_lag_22890; auto14230_stock_bond_corr_regime; auto14074_vix_term_structure.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30081
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_19815; sp1_lead_lag_22890; auto14230_stock_bond_corr_regime; auto14074_vix_term_structure."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "HYG", "XLK", "SHY", "SPY", "GLD", "IEF", "TLT", "^VIX", "^VIX3M"]
    trade_symbols = ["QQQ", "XLK", "IEF", "TLT", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.12, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'GLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 40, 'trend': 160}, 'overlays': [], 'trade_symbols': None}, {'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'QQQ', 'GLD', 'SPY'], 'params': {'n': 4, 'threshold': 1.0, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
