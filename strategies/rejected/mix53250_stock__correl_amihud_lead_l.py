"""Backlog idea #53250 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_33382; sp1_correlation_regime_28290; sp5_amihud_regime_51033; sp1_lead_lag_22710.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53250
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_33382; sp1_correlation_regime_28290; sp5_amihud_regime_51033; sp1_lead_lag_22710."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "GLD", "SSO", "IEF", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SHY", "LQD", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "SSO", "SPY", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'GLD', 'SSO', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'SPY', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 10, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
