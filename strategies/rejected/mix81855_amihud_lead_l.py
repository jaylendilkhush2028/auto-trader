"""Backlog idea #81855 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68613; auto57217_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81855
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68613; auto57217_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "UPRO", "LQD", "QQQ", "SHY", "SPY", "TQQQ"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 111, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
