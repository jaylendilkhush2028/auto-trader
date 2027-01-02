"""Backlog idea #500715 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto490022_ibs_reversion; g_ratio_xrt_xlp_50_qld_shy; auto486252_correlation_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500715
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto490022_ibs_reversion; g_ratio_xrt_xlp_50_qld_shy; auto486252_correlation_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XRT", "XLP", "QLD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 16, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'QLD', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = ['market_trend']
