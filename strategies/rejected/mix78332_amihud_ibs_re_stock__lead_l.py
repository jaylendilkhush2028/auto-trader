"""Backlog idea #78332 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp6_amihud_regime_67254; auto57665_ibs_reversion; sp5_stock_bond_corr_regime_49828; sp1_lead_lag_23682.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78332
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp6_amihud_regime_67254; auto57665_ibs_reversion; sp5_stock_bond_corr_regime_49828; sp1_lead_lag_23682."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "TLT", "GLD", "SPY", "XLK", "XLY", "HYG", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "XLK", "TLT", "XLY", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['QQQ', 'TQQQ', 'TLT', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 5, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.96, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'XLY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
