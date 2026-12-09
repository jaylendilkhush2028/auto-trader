"""Backlog idea #39617 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_33019; sp1_lead_lag_24534; sp1_ibs_reversion_20139.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39617
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_33019; sp1_lead_lag_24534; sp1_ibs_reversion_20139."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "XLK", "HYG", "SHY", "SPY", "XLY", "QLD", "IEF", "UPRO"]
    trade_symbols = ["QQQ", "TLT", "XLK", "QLD", "IEF", "UPRO"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 8, 'trend': 140}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLY', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.225, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
