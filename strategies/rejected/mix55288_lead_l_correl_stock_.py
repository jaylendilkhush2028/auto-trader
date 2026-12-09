"""Backlog idea #55288 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24077; sp2_correlation_regime_35167; auto14274_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55288
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24077; sp2_correlation_regime_35167; auto14274_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "GLD", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "SHY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 15, 'lookback': 806, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
