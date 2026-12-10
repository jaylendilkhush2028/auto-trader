"""Backlog idea #184683 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp9_amihud_regime_105235; ix77728_correlation_regime; sp7_ibs_reversion_70539.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184683
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp9_amihud_regime_105235; ix77728_correlation_regime; sp7_ibs_reversion_70539."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "SHY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ"]
    trade_symbols = ["SMH", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'SHY', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 4, 'lookback': 252, 'q': 0.75, 'mode': 'avoid', 'trend': 25, 'freq': 'W', 'fast': 4}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
