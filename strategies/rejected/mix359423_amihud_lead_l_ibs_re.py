"""Backlog idea #359423 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp15_amihud_regime_178691; g_lead_hyg_20_qld_shy; sp16_ibs_reversion_188374.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 359423
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp15_amihud_regime_178691; g_lead_hyg_20_qld_shy; sp16_ibs_reversion_188374."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "TQQQ", "HYG", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 29, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
