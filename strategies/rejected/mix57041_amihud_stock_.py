"""Backlog idea #57041 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp5_amihud_regime_51158; sp2_stock_bond_corr_regime_33922.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57041
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp5_amihud_regime_51158; sp2_stock_bond_corr_regime_33922."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "IEF", "QQQ", "TLT", "SPY", "SSO", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 252, 'q': 0.7, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
