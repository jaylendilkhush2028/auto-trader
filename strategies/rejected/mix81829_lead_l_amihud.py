"""Backlog idea #81829 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp4_lead_lag_44048; sp6_amihud_regime_68613.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81829
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp4_lead_lag_44048; sp6_amihud_regime_68613."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "IEF", "TQQQ", "IWM", "SMH", "GLD", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
