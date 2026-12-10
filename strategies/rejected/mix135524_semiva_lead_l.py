"""Backlog idea #135524 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp7_semivariance_regime_74258; sp4_lead_lag_44006.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135524
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp7_semivariance_regime_74258; sp4_lead_lag_44006."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "SHY", "HYG", "QQQ", "SPY", "IEF", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "TLT"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 42, 'lookback': 756, 'q': 0.75, 'mode': 'switch', 'target': 0.15, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
