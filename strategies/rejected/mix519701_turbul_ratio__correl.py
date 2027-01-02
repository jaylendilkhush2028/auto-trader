"""Backlog idea #519701 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp24_turbulence_regime_498263; g_ratio_xly_xlp_50_tqqq_shy; ix429360_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519701
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp24_turbulence_regime_498263; g_ratio_xly_xlp_50_tqqq_shy; ix429360_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TLT", "GLD", "XLK", "XLY", "XLP", "TQQQ", "SHY", "XLF", "XLE", "XLV", "XLI", "XLU", "XLB", "QQQ", "IEF"]
    trade_symbols = ["XLK", "TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'XLK'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 504, 'smooth': 21, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.5, 'risk_on': 'XLK', 'risk_off': 'cash', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
