"""Backlog idea #438204 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix378257_stock_bond_corr_regime; ix378224_lead_lag; sp10_ibs_reversion_115959; sp23_seasonal_switch_432515.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438204
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix378257_stock_bond_corr_regime; ix378224_lead_lag; sp10_ibs_reversion_115959; sp23_seasonal_switch_432515."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IEF", "SMH", "TQQQ", "LQD", "QQQ", "TLT", "SHY"]
    trade_symbols = ["SPY", "IEF", "SMH", "TQQQ", "QQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'trend': 180}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 110, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'SPY', 'SHY'], 'params': {'risky': ['QQQ'], 'safe': ['SHY'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
