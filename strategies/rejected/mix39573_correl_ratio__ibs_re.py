"""Backlog idea #39573 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix38937_correlation_regime; auto14014_ratio_regime; c5_ov_breakeven_g_ibs_smh_0p1_0p7_10_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39573
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix38937_correlation_regime; auto14014_ratio_regime; c5_ov_breakeven_g_ibs_smh_0p1_0p7_10_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "SPY", "IEF", "GLD", "SMH"]
    trade_symbols = ["UPRO", "TLT", "GLD", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 76, 'q': 0.7, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF', 'GLD', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 38, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
