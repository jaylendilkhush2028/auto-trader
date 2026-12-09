"""Backlog idea #53258 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28081; sp1_ibs_reversion_20684; sp5_amihud_regime_51049; sp5_stock_bond_corr_regime_49435.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53258
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28081; sp1_ibs_reversion_20684; sp5_amihud_regime_51049; sp5_stock_bond_corr_regime_49435."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "UPRO", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "UPRO", "SMH", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 252, 'q': 0.85, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'SMH'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 63, 'lookback': 126, 'q': 0.9, 'mode': 'rebound', 'trend': 100, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 94}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
