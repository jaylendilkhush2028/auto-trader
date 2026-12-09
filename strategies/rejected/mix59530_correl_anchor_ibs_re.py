"""Backlog idea #59530 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp5_correlation_regime_50172; sp2_anchor_52w_37963; sp1_ibs_reversion_21202.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59530
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp5_correlation_regime_50172; sp2_anchor_52w_37963; sp1_ibs_reversion_21202."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "UPRO", "GLD", "QQQ", "TQQQ"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SHY', 'UPRO', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'anchor_52w', 'symbols': ['QQQ', 'TQQQ', 'SHY'], 'params': {'anchor': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'window': 126, 'hist': 756, 'beta': 1.0, 'mode': 'level', 'freq': 'W', 'thr': 0.85}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
