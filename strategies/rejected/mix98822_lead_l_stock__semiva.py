"""Backlog idea #98822 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22463; sp8_stock_bond_corr_regime_89117; sp7_semivariance_regime_74790.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98822
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22463; sp8_stock_bond_corr_regime_89117; sp7_semivariance_regime_74790."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "TLT", "SHY", "TQQQ", "QQQ", "IWM", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "TLT", "IEF", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SHY', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 128}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 756, 'q': 0.6, 'mode': 'switch', 'target': 0.2, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
