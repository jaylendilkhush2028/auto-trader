"""Backlog idea #502448 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto490084_correlation_regime; evo493769_auto490023_ibs_reversion; sp24_trend_and_vol_493831 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502448
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto490084_correlation_regime; evo493769_auto490023_ibs_reversion; sp24_trend_and_vol_493831 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SHY", "SPY", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SHY', 'SPY', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.105, 'exit': 0.495, 'max_hold': 13, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
