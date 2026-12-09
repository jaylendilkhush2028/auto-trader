"""Backlog idea #47879 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32621; sp1_lead_lag_22613.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47879
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32621; sp1_lead_lag_22613."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "HYG", "XLK", "TQQQ"]
    trade_symbols = ["QQQ", "IEF", "QLD", "XLK"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 6, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'QLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': False}
    overlays = []
