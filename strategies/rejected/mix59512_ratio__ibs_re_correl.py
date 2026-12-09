"""Backlog idea #59512 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto13951_ratio_regime; sp1_ibs_reversion_18832; sp2_correlation_regime_34507.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59512
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto13951_ratio_regime; sp1_ibs_reversion_18832; sp2_correlation_regime_34507."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "TLT", "UPRO", "TQQQ", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SPY", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "UPRO", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'UPRO', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 70, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 13, 'lookback': 126, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
