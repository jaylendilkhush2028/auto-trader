"""Backlog idea #55348 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix38990_correlation_regime; sp1_ibs_reversion_19782; ix54719_wf_model.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55348
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix38990_correlation_regime; sp1_ibs_reversion_19782; ix54719_wf_model."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "QLD", "QQQ"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "QQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 806, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['QQQ'], 'params': {'model': 'knn', 'thr': 0.44, 'train': 600}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
