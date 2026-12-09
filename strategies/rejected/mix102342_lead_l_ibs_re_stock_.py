"""Backlog idea #102342 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57623_lead_lag; sp1_ibs_reversion_18936; sp8_stock_bond_corr_regime_89832.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 102342
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57623_lead_lag; sp1_ibs_reversion_18936; sp8_stock_bond_corr_regime_89832."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TQQQ", "TLT", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "SMH", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH', 'IEF'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 26, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
