"""Backlog idea #30219 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_24289; sp1_ratio_regime_22538.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30219
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_24289; sp1_ratio_regime_22538."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TLT", "UPRO", "XLI", "XLU", "QQQ", "SHY", "IWM", "QLD"]
    trade_symbols = ["UPRO", "TLT", "QLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT', 'UPRO'], 'params': {'leader': 'HYG', 'n': 32, 'risk_on': ['UPRO'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'SPY', 'IWM', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
