"""Backlog idea #187778 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp9_amihud_regime_106324; sp1_lead_lag_23077; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 187778
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp9_amihud_regime_106324; sp1_lead_lag_23077; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "SSO", "HYG", "QQQ", "IEF", "SPY"]
    trade_symbols = ["SSO", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ', 'SSO'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'GLD', 'n': 42, 'lookback': 252, 'q': 0.3, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly'], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
