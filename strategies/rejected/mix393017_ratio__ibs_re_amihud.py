"""Backlog idea #393017 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp22_ratio_regime_363877; sp22_ibs_reversion_362887; sp15_amihud_regime_178373.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 393017
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp22_ratio_regime_363877; sp22_ibs_reversion_362887; sp15_amihud_regime_178373."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "QLD", "TQQQ", "IWM", "SMH", "GLD"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
