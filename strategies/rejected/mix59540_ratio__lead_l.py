"""Backlog idea #59540 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto14150_ratio_regime; auto57217_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59540
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto14150_ratio_regime; auto57217_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SPY", "SHY", "TQQQ", "LQD", "QQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'SHY', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 160, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 111, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
