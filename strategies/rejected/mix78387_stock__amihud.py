"""Backlog idea #78387 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp5_stock_bond_corr_regime_49541; sp6_amihud_regime_67409.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78387
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp5_stock_bond_corr_regime_49541; sp6_amihud_regime_67409."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "SPY", "SSO", "TLT", "GLD", "TQQQ", "DIA", "SHY", "QLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'SPY', 'SSO', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 20, 'trend': 125}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'QLD', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.75, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
