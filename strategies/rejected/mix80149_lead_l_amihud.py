"""Backlog idea #80149 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp4_lead_lag_44056; sp6_amihud_regime_66483.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80149
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp4_lead_lag_44056; sp6_amihud_regime_66483."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "GLD", "SSO", "TQQQ", "IWM", "SPY"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'GLD', 'SSO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 42, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 252, 'q': 0.75, 'mode': 'avoid', 'trend': 0, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
