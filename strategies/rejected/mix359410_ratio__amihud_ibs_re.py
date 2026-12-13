"""Backlog idea #359410 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xhb_spy_200_qld_shy; sp12_amihud_regime_146796; evo232993_sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 359410
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xhb_spy_200_qld_shy; sp12_amihud_regime_146796; evo232993_sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "QLD", "SHY", "IWM", "UPRO", "TLT", "QQQ", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.216, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
