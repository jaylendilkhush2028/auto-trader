"""Backlog idea #98843 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp8_stock_bond_corr_regime_89290; sp1_ibs_reversion_19404; sp1_lead_lag_22175.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98843
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp8_stock_bond_corr_regime_89290; sp1_ibs_reversion_19404; sp1_lead_lag_22175."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IEF", "SMH", "TQQQ", "HYG", "XLK"]
    trade_symbols = ["SPY", "IEF", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
