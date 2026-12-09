"""Backlog idea #74982 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_66784; sp1_ratio_regime_22604.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74982
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_66784; sp1_ratio_regime_22604."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "XLI", "XLU", "XLK", "TLT", "SHY", "QLD"]
    trade_symbols = ["SMH", "GLD", "QLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 400, 'freq': 'W', 'fast': 2}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'TLT', 'SHY', 'GLD', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
