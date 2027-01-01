"""Backlog idea #410699 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; sp15_amihud_regime_178373; g_ratio_xly_xlp_200_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 410699
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; sp15_amihud_regime_178373; g_ratio_xly_xlp_200_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "SMH", "GLD", "XLY", "XLP", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "UPRO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
