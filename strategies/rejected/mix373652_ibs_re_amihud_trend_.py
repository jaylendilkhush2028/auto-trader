"""Backlog idea #373652 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_188374; sp15_amihud_regime_178373; sp21_trend_and_vol_307319.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373652
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_188374; sp15_amihud_regime_178373; sp21_trend_and_vol_307319."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "SMH", "GLD", "SPY", "QQQ"]
    trade_symbols = ["TQQQ", "GLD", "SPY", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 25, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
