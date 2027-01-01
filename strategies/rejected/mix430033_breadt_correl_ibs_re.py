"""Backlog idea #430033 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix371133_breadth_regime; ix372986_correlation_regime; ix374616_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430033
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix371133_breadth_regime; ix372986_correlation_regime; ix374616_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "QLD"]
    trade_symbols = ["SPY", "GLD", "QQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 480, 'threshold': 0.35, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 484, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 15, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
