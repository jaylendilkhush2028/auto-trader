"""Backlog idea #171078 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix86560_vrp_switch; auto57570_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 171078
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix86560_vrp_switch; auto57570_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "SPY", "TQQQ", "SHY", "HYG", "XLK", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'SHY'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'n': 12}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
