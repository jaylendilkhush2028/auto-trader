"""Backlog idea #102387 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_21653; ix43786_correlation_regime; sp8_stock_bond_corr_regime_89725; sp1_ibs_reversion_21284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 102387
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_21653; ix43786_correlation_regime; sp8_stock_bond_corr_regime_89725; sp1_ibs_reversion_21284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "QLD", "SPY", "SMH", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "GLD", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TQQQ', 'SMH', 'TLT', 'GLD'], 'params': {'eq': 'SMH', 'bond': 'GLD', 'n': 8, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD', 'SMH']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
