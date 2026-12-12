"""Backlog idea #325393 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp18_sma_switch_213822; sp14_correlation_regime_166978.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325393
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp18_sma_switch_213822; sp14_correlation_regime_166978."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SPY", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ"]
    trade_symbols = ["XLK", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'UPRO', 'XLK'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
