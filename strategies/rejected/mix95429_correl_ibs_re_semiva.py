"""Backlog idea #95429 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57507_correlation_regime; sp1_ibs_reversion_20237; sp7_semivariance_regime_74453.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95429
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57507_correlation_regime; sp1_ibs_reversion_20237; sp7_semivariance_regime_74453."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "TQQQ", "QQQ", "SMH", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "SMH", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 101, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['QQQ', 'SMH', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 10, 'lookback': 252, 'q': 0.85, 'mode': 'scale', 'target': 0.1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': False}
    overlays = []
