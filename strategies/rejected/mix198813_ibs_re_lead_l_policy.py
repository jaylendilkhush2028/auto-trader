"""Backlog idea #198813 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20056; sp1_lead_lag_24053; sp16_policy_stance_regime_192179.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 198813
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20056; sp1_lead_lag_24053; sp16_policy_stance_regime_192179."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "SHY", "DIA", "BIL", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QLD', 'GLD'], 'params': {'gauge': 'front', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 42, 'signal': 'ret', 'thr': 0.01, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
