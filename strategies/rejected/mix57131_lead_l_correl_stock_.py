"""Backlog idea #57131 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_21639; sp1_correlation_regime_27957; sp2_stock_bond_corr_regime_34117.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57131
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_21639; sp1_correlation_regime_27957; sp2_stock_bond_corr_regime_34117."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "IWM", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "TLT"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "GLD", "XLK", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'IWM', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 756, 'q': 0.6, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ', 'IEF'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 10, 'trend': 125}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
