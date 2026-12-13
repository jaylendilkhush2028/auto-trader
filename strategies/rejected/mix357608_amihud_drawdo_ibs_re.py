"""Backlog idea #357608 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_amihud_regime_215962; g_ddc_tqqq_15_20; sp13_ibs_reversion_154269.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 357608
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_amihud_regime_215962; g_ddc_tqqq_15_20; sp13_ibs_reversion_154269."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
