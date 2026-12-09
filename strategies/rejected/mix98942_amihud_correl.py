"""Backlog idea #98942 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_66612; sp2_correlation_regime_35426.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98942
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_66612; sp2_correlation_regime_35426."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "SSO", "TQQQ"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 34, 'lookback': 378, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'SSO', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
