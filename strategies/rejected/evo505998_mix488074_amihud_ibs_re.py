"""Backlog idea #505998 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix487562_amihud_regime; ix432901_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 505998
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix487562_amihud_regime; ix432901_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "UPRO", "TQQQ"]
    trade_symbols = ["UPRO", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'UPRO'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 42, 'lookback': 315, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 13, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
