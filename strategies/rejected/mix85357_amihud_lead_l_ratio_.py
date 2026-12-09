"""Backlog idea #85357 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57530_amihud_regime; auto57217_lead_lag; auto57465_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85357
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57530_amihud_regime; auto57217_lead_lag; auto57465_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "TQQQ", "SHY", "TLT", "LQD", "QQQ", "SPY", "XLI", "XLU", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "SHY", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 111, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
