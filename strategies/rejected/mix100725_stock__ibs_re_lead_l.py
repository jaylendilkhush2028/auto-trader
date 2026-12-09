"""Backlog idea #100725 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp8_stock_bond_corr_regime_89518; sp1_ibs_reversion_20874; sp1_lead_lag_24180.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100725
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp8_stock_bond_corr_regime_89518; sp1_ibs_reversion_20874; sp1_lead_lag_24180."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "TQQQ", "HYG", "SHY", "SPY", "XLY"]
    trade_symbols = ["XLK", "TLT", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 141}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
