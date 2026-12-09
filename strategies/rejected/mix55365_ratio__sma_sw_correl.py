"""Backlog idea #55365 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto14025_ratio_regime; sp3_sma_switch_42416; sp1_correlation_regime_27635.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55365
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto14025_ratio_regime; sp3_sma_switch_42416; sp1_correlation_regime_27635."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLF", "XLU", "SPY", "GLD", "TQQQ", "QQQ", "XLK", "QLD", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "UPRO", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "UPRO", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLF', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLF', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'XLK', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 30, 'lookback': 504, 'q': 0.75, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': False}
    overlays = []
