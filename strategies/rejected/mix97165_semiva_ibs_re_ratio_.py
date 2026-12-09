"""Backlog idea #97165 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74818; sp1_ibs_reversion_20301; g_ratio_eem_spy_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97165
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74818; sp1_ibs_reversion_20301; g_ratio_eem_spy_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "IEF", "QLD", "EEM"]
    trade_symbols = ["TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['SPY', 'TQQQ', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 21, 'lookback': 504, 'q': 0.6, 'mode': 'switch', 'target': 0.1, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
