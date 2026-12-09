"""Backlog idea #97102 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_21027; sp8_stock_bond_corr_regime_88927; sp5_correlation_regime_49971.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97102
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_21027; sp8_stock_bond_corr_regime_88927; sp5_correlation_regime_49971."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "QQQ", "TLT", "SPY", "SMH", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ"]
    trade_symbols = ["UPRO", "SMH", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SMH', 'SHY'], 'params': {'eq': 'SMH', 'bond': 'SHY', 'n': 21, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 101, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
