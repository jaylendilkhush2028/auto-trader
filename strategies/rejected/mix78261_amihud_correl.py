"""Backlog idea #78261 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto57535_amihud_regime; sp1_correlation_regime_29235.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78261
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto57535_amihud_regime; sp1_correlation_regime_29235."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "SHY", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["UPRO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'SHY', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 5, 'lookback': 504, 'q': 0.9, 'mode': 'avoid', 'trend': 25, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 21, 'lookback': 126, 'q': 0.8, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
