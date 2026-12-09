"""Backlog idea #55412 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_19250; g_ratio_xli_xlu_200_qld_ief; sp2_correlation_regime_34731.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55412
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_19250; g_ratio_xli_xlu_200_qld_ief; sp2_correlation_regime_34731."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLI", "XLU", "QLD", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SPY"]
    trade_symbols = ["TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 605, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
