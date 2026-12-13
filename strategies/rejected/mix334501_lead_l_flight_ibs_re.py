"""Backlog idea #334501 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp16_lead_lag_189577; sp18_flight_to_safety_regime_216614; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 334501
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp16_lead_lag_189577; sp18_flight_to_safety_regime_216614; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "IEF", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'flight_to_safety_regime', 'symbols': ['GLD', 'QQQ'], 'params': {'stock': 'QQQ', 'haven': 'GLD', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'z': 1.0, 'vol': 63, 'n': 10, 'k': 1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
