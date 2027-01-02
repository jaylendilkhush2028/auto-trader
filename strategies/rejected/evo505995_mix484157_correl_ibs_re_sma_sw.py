"""Backlog idea #505995 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix420635_correlation_regime; ix432901_ibs_reversion; ix480057_sma_switch | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 505995
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix420635_correlation_regime; ix432901_ibs_reversion; ix480057_sma_switch | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "SMH", "QQQ", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 423, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 13, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'XLK', 'GLD'], 'params': {'on': 'QQQ', 'n': 470, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = ['market_trend']
