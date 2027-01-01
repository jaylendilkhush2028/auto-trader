"""Backlog idea #428347 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo232993_sp10_ibs_reversion_115959; ix369407_correlation_regime; g_sma_tqqq_200_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428347
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo232993_sp10_ibs_reversion_115959; ix369407_correlation_regime; g_sma_tqqq_200_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "SMH", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.216, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'GLD', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 12, 'lookback': 504, 'q': 0.99, 'trend': 100, 'freq': 'W'}, 'overlays': ['crash_vol', 'atr_filter'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
