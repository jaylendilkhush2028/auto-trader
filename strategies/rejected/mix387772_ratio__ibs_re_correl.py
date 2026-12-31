"""Backlog idea #387772 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_50_qld_ief; sp16_ibs_reversion_188374; sp5_correlation_regime_50218.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 387772
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_50_qld_ief; sp16_ibs_reversion_188374; sp5_correlation_regime_50218."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "QLD", "IEF", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'QLD', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
