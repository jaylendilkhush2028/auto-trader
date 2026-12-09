"""Backlog idea #38756 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20995; sp1_lead_lag_22463; sp2_stock_bond_corr_regime_32857.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38756
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20995; sp1_lead_lag_22463; sp2_stock_bond_corr_regime_32857."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "HYG", "XLK", "IEF", "TLT", "SHY", "TQQQ"]
    trade_symbols = ["UPRO", "TQQQ", "SHY", "XLK", "TLT", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'max_hold': 6, 'entry': 0.14}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF'], 'params': {'eq': 'XLK', 'bond': 'IEF', 'n': 5, 'trend': 225}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
