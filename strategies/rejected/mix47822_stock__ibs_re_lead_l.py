"""Backlog idea #47822 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32825; sp4_ibs_reversion_43499; sp1_lead_lag_21639.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47822
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32825; sp4_ibs_reversion_43499; sp1_lead_lag_21639."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "QLD", "HYG", "IEF", "IWM"]
    trade_symbols = ["QLD", "TLT", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 150}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'IWM', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
