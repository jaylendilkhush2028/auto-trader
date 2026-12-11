"""Backlog idea #240596 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp20_housing_lead_regime_238839; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 240596
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp20_housing_lead_regime_238839; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["ITB", "IWM", "QQQ", "SHY", "TQQQ"]
    trade_symbols = ["QQQ", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'housing_lead_regime', 'symbols': ['ITB', 'IWM', 'QQQ', 'SHY'], 'params': {'signal': 'ITB', 'base': 'IWM', 'mode': 'ret', 'n': 21, 'thr': 0.0, 'confirm': 1, 'risk_on': 'QQQ', 'risk_off': 'SHY', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
