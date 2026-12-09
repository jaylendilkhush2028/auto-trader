"""Backlog idea #85430 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57793_amihud_regime; sp1_lead_lag_23203.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85430
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57793_amihud_regime; sp1_lead_lag_23203."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "UPRO", "LQD", "QQQ", "SHY", "TQQQ", "GLD"]
    trade_symbols = ["UPRO", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'UPRO'], 'params': {'gauge': 'DIA', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 756, 'q': 0.9, 'mode': 'rebound', 'trend': 50, 'freq': 'W', 'fast': 10}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ', 'GLD'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
