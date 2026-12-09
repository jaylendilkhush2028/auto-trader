"""Backlog idea #55347 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22009; sp2_stock_bond_corr_regime_33096; sp4_ibs_reversion_43699.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55347
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22009; sp2_stock_bond_corr_regime_33096; sp4_ibs_reversion_43699."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TLT", "TQQQ", "UPRO"]
    trade_symbols = ["TQQQ", "TLT", "XLK", "UPRO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 105}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
