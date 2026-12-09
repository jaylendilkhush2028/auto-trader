"""Backlog idea #95432 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix58804_ibs_reversion; sp7_semivariance_regime_74638; sp1_lead_lag_22710.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95432
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix58804_ibs_reversion; sp7_semivariance_regime_74638; sp1_lead_lag_22710."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "SHY", "LQD", "IEF"]
    trade_symbols = ["TQQQ", "QQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['QQQ', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 252, 'q': 0.7, 'mode': 'scale', 'target': 0.2, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
