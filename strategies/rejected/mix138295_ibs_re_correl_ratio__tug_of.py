"""Backlog idea #138295 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp7_ibs_reversion_70884; auto53494_correlation_regime; g_ratio_xli_xlu_50_tqqq_shy; sp11_tug_of_war_regime_133074.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 138295
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp7_ibs_reversion_70884; auto53494_correlation_regime; g_ratio_xli_xlu_50_tqqq_shy; sp11_tug_of_war_regime_133074."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SHY", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "SHY", "XLK", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 5, 'lookback': 126, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'tug_of_war_regime', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'GLD', 'n': 5, 'mode': 'divergence', 'ma': 20, 'thr': 0.02, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = []
