"""Backlog idea #83535 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp5_amihud_regime_51092; sp1_correlation_regime_28788; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83535
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp5_amihud_regime_51092; sp1_correlation_regime_28788; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.7, 'mode': 'rebound', 'trend': 100, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 21, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
