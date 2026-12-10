"""Backlog idea #187812 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_23077; sp7_ibs_reversion_70696; sp9_amihud_regime_106014.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 187812
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_23077; sp7_ibs_reversion_70696; sp9_amihud_regime_106014."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TQQQ", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.25, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'QLD', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
