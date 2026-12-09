"""Backlog idea #47860 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28837; sp1_ratio_regime_22730; sp1_ibs_reversion_20730; sp1_lead_lag_23964.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47860
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28837; sp1_ratio_regime_22730; sp1_ibs_reversion_20730; sp1_lead_lag_23964."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "QQQ", "IEF", "QLD", "HYG", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "IEF", "QLD", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 756, 'q': 0.9, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.21, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SMH'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
