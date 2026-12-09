"""Backlog idea #100636 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_21284; sp8_stock_bond_corr_regime_89302; sp7_semivariance_regime_74404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100636
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_21284; sp8_stock_bond_corr_regime_89302; sp7_semivariance_regime_74404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "TLT", "SMH", "IWM"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 3, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 756, 'q': 0.8, 'mode': 'switch', 'target': 0.1, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
