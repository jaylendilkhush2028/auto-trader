"""Backlog idea #59450 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32974; sp1_lead_lag_24221.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59450
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32974; sp1_lead_lag_24221."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ", "LQD", "QQQ", "SHY", "QLD"]
    trade_symbols = ["XLK", "TLT", "SPY", "TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 225}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'QLD'], 'params': {'leader': 'LQD', 'n': 81, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
