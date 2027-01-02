"""Backlog idea #507904 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix491563_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507904
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix491563_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "SMH", "GLD", "UPRO"]
    trade_symbols = ["TQQQ", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 25, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = []
