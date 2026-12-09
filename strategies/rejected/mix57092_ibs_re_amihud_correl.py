"""Backlog idea #57092 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp4_ibs_reversion_43674; sp5_amihud_regime_51056; sp5_correlation_regime_50139.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57092
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp4_ibs_reversion_43674; sp5_amihud_regime_51056; sp5_correlation_regime_50139."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "DIA", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'UPRO'], 'params': {'gauge': 'DIA', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 756, 'q': 0.9, 'mode': 'rebound', 'trend': 50, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 197, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
