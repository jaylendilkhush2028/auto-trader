"""Backlog idea #240530 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp12_sma_switch_143219; sp10_ibs_reversion_115959; sp20_housing_lead_regime_238779.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 240530
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp12_sma_switch_143219; sp10_ibs_reversion_115959; sp20_housing_lead_regime_238779."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "UPRO", "SHY", "SPY", "QLD", "TQQQ", "XHB", "GLD"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "QQQ", "GLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'UPRO', 'SHY', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'housing_lead_regime', 'symbols': ['SPY', 'XHB', 'QQQ', 'GLD'], 'params': {'signal': 'XHB', 'base': 'SPY', 'mode': 'ret', 'n': 63, 'thr': -0.1, 'confirm': 1, 'risk_on': 'QQQ', 'risk_off': 'GLD', 'trend': 0, 'freq': 'M'}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
