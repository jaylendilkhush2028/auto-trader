"""Backlog idea #100682 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp8_stock_bond_corr_regime_89345; sp1_ibs_reversion_20527; sp1_lead_lag_23893.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100682
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp8_stock_bond_corr_regime_89345; sp1_ibs_reversion_20527; sp1_lead_lag_23893."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TQQQ", "SMH", "HYG", "XLK"]
    trade_symbols = ["QQQ", "IEF", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TQQQ', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 9, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'SMH']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.18, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
