"""Backlog idea #431742 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix374638_correlation_regime; sp10_ibs_reversion_115959; ix374626_dollar_cycle_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431742
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix374638_correlation_regime; sp10_ibs_reversion_115959; ix374626_dollar_cycle_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "QLD", "TQQQ", "UUP", "QQQ", "GLD"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "QQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': ['atr_filter'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'QQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 315, 'signal': 'pct', 'thr': 0.0, 'ma': 100, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = ['market_trend']
