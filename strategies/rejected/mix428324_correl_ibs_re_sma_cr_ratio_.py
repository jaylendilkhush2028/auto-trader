"""Backlog idea #428324 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp17_correlation_regime_202219; sp19_ibs_reversion_221085; g_cross_tqqq_50_150; ix369412_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428324
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp17_correlation_regime_202219; sp19_ibs_reversion_221085; g_cross_tqqq_50_150; ix369412_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD", "XLK", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 106, 'q': 0.75, 'trend': 125, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_cross', 'symbols': ['TQQQ'], 'params': {'fast': 50, 'slow': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 160, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': False}
    overlays = []
