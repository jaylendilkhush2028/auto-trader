"""Backlog idea #76243 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp4_lead_lag_44098; auto57523_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76243
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp4_lead_lag_44098; auto57523_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "TQQQ", "XLK", "TLT", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ', 'XLK', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'QLD', 'GLD', 'TLT', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 26, 'lookback': 126, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
