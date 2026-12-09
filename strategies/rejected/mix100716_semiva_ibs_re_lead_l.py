"""Backlog idea #100716 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74442; auto53521_ibs_reversion; sp1_lead_lag_21653.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100716
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74442; auto53521_ibs_reversion; sp1_lead_lag_21653."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "IEF", "LQD", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['QQQ', 'TQQQ', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 21, 'lookback': 126, 'q': 0.7, 'mode': 'switch', 'target': 0.12, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
