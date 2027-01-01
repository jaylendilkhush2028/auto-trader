"""Backlog idea #428358 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp13_ibs_reversion_154269; ix369392_semivariance_regime; g_lead_hyg_63_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428358
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp13_ibs_reversion_154269; ix369392_semivariance_regime; g_lead_hyg_63_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "QQQ", "SHY", "HYG", "QLD"]
    trade_symbols = ["TQQQ", "QQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'QQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 202, 'q': 0.85, 'mode': 'switch', 'target': 0.1, 'trend': 200, 'freq': 'D'}, 'overlays': ['atr_filter'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
