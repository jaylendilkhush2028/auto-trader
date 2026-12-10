"""Backlog idea #184612 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp15_inflation_surge_regime_179647; sp1_ibs_reversion_19404; sp1_lead_lag_24053.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184612
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp15_inflation_surge_regime_179647; sp1_ibs_reversion_19404; sp1_lead_lag_24053."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TIP", "IEF", "DBC", "QLD", "SHY", "TQQQ", "LQD", "QQQ", "DIA"]
    trade_symbols = ["QLD", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD', 'SHY'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'SHY', 'n': 42, 'signal': 'ret', 'thr': 0.01, 'lookback': 252, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
