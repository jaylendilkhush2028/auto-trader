"""Backlog idea #30169 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_smh_spy_200_sso_shy; sp1_ibs_reversion_20527; sp1_lead_lag_23656.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30169
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_smh_spy_200_sso_shy; sp1_ibs_reversion_20527; sp1_lead_lag_23656."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "SSO", "SHY", "TQQQ", "LQD", "QQQ", "UPRO", "GLD"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.18, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'UPRO', 'GLD'], 'params': {'leader': 'LQD', 'n': 198, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
