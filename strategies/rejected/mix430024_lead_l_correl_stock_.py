"""Backlog idea #430024 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_shy; ix372859_correlation_regime; ix372906_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430024
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_shy; ix372859_correlation_regime; ix372906_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "TLT", "XLK", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'TLT', 'n': 30, 'lookback': 126, 'q': 0.85, 'trend': 60, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'GLD'], 'params': {'eq': 'XLK', 'bond': 'GLD', 'n': 6, 'trend': 225}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
