"""Backlog idea #47752 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20301; sp1_correlation_regime_29755; sp1_ratio_regime_22894; sp1_wf_model_25743.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47752
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20301; sp1_correlation_regime_29755; sp1_ratio_regime_22894; sp1_wf_model_25743."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "TQQQ", "SMH"]
    trade_symbols = ["QLD", "TQQQ", "GLD", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 21, 'lookback': 756, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'random_forest', 'refit': 132}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
