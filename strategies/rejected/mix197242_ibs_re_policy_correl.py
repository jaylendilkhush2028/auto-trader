"""Backlog idea #197242 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20056; sp16_policy_stance_regime_191994; auto57373_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 197242
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20056; sp16_policy_stance_regime_191994; auto57373_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SHY", "BIL", "QLD", "XLU", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB"]
    trade_symbols = ["TQQQ", "QLD", "XLU", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QLD', 'XLU'], 'params': {'gauge': 'front', 'risk_on': 'QLD', 'risk_off': 'XLU', 'n': 10, 'signal': 'ret', 'thr': 0.01, 'lookback': 504, 'scale': False, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 12, 'lookback': 252, 'q': 0.875, 'trend': 188, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
