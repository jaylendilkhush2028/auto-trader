"""Backlog idea #405315 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix101894_ratio_regime; sp22_amihud_regime_363991; sp13_ibs_reversion_154269.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 405315
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix101894_ratio_regime; sp22_amihud_regime_363991; sp13_ibs_reversion_154269."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "GLD", "UPRO", "IWM", "TQQQ"]
    trade_symbols = ["UPRO", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD', 'UPRO'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 64, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
