"""Backlog idea #428252 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_187850; ix369325_lead_lag; ix369488_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428252
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_187850; ix369325_lead_lag; ix369488_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "QQQ", "IEF", "SPY", "GLD", "TLT", "QLD"]
    trade_symbols = ["TQQQ", "QQQ", "TLT", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TLT'], 'params': {'leader': 'HYG', 'n': 67, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TLT'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 6, 'trend': 168}, 'overlays': ['crash_vol', 'atr_filter'], 'trade_symbols': ['QQQ', 'TLT', 'QLD']}], 'risk_parity': False}
    overlays = []
