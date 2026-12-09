"""Backlog idea #100656 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_shy; sp8_stock_bond_corr_regime_89434; sp1_ibs_reversion_21168.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100656
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_shy; sp8_stock_bond_corr_regime_89434; sp1_ibs_reversion_21168."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "SHY", "SPY", "IEF", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'trend': 375, 'n': 94}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
