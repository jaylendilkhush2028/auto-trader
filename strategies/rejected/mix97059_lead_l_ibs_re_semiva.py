"""Backlog idea #97059 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp4_lead_lag_44098; sp1_ibs_reversion_19404; sp7_semivariance_regime_74843.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97059
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp4_lead_lag_44098; sp1_ibs_reversion_19404; sp7_semivariance_regime_74843."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "TQQQ", "XLK", "TLT", "DIA", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "DIA", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ', 'XLK', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['SPY', 'DIA', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'DIA', 'risk_off': 'GLD', 'n': 21, 'lookback': 504, 'q': 0.75, 'mode': 'good_out', 'target': 0.2, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['DIA', 'GLD']}], 'risk_parity': True}
    overlays = []
