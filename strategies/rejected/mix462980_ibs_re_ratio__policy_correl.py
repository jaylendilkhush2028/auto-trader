"""Backlog idea #462980 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp10_ibs_reversion_115959; g_ratio_smh_spy_200_tqqq_shy; ix432952_policy_stance_regime; ix420521_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 462980
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp10_ibs_reversion_115959; g_ratio_smh_spy_200_tqqq_shy; ix432952_policy_stance_regime; ix420521_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "SPY", "SHY", "BIL", "QQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "GLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QQQ', 'GLD'], 'params': {'gauge': 'front', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 63, 'signal': 'pct', 'thr': 0.1, 'lookback': 504, 'scale': False, 'trend': 200, 'freq': 'M'}, 'overlays': ['atr_filter'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'UPRO', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 17, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
