"""Backlog idea #95428 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74300; sp1_correlation_regime_27710; sp1_ibs_reversion_20738.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95428
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74300; sp1_correlation_regime_27710; sp1_ibs_reversion_20738."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "UPRO", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['QQQ', 'UPRO', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.6, 'mode': 'scale', 'target': 0.1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 252, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 18, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
