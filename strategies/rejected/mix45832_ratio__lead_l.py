"""Backlog idea #45832 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ratio_regime_22538; sp1_lead_lag_24302.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45832
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ratio_regime_22538; sp1_lead_lag_24302."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "TLT", "SHY", "SPY", "IWM", "QLD", "HYG", "IEF"]
    trade_symbols = ["QLD", "SHY", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'SPY', 'IWM', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 56, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
