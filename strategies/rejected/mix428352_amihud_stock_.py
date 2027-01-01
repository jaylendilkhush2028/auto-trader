"""Backlog idea #428352 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix367703_amihud_regime; ix369377_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428352
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix367703_amihud_regime; ix369377_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "UPRO", "SHY", "SPY", "XLK", "TLT", "IEF", "SMH", "TQQQ"]
    trade_symbols = ["QQQ", "SHY", "XLK", "TLT", "IEF", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['QQQ', 'UPRO', 'SHY', 'SPY'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 252, 'q': 0.475, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 2}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 6, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
