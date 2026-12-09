"""Backlog idea #38746 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_19319; sp1_correlation_regime_29048; sp2_stock_bond_corr_regime_32818; sp1_lead_lag_22124.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38746
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_19319; sp1_correlation_regime_29048; sp2_stock_bond_corr_regime_32818; sp1_lead_lag_22124."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "SPY", "SSO", "HYG", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "SSO", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 21, 'lookback': 756, 'q': 0.6, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SSO'], 'params': {'eq': 'SSO', 'bond': 'TLT', 'n': 12, 'trend': 100}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 60, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
