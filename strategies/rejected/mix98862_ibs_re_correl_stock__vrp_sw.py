"""Backlog idea #98862 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_18967; sp1_correlation_regime_29024; sp8_stock_bond_corr_regime_89210; ix86560_vrp_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98862
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_18967; sp1_correlation_regime_29024; sp8_stock_bond_corr_regime_89210; ix86560_vrp_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "QQQ", "TLT", "SMH", "SPY", "^VIX", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "TLT", "XLK", "SMH", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH', 'SPY'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 10, 'trend': 300}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH']}, {'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'SHY'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'n': 12}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
