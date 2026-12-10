"""Backlog idea #115977 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_correlation_regime_35063; sp6_amihud_regime_68573; sp1_ibs_reversion_20237.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 115977
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_correlation_regime_35063; sp6_amihud_regime_68573; sp1_ibs_reversion_20237."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SMH", "UPRO", "DIA", "SHY", "TQQQ", "TLT"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SMH', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'TQQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
