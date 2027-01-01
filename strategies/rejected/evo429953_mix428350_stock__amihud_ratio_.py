"""Backlog idea #429953 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix369302_stock_bond_corr_regime; ix369440_amihud_regime; ix367744_ratio_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429953
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix369302_stock_bond_corr_regime; ix369440_amihud_regime; ix367744_ratio_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "GLD", "IWM", "SMH", "IEF", "EEM", "SHY"]
    trade_symbols = ["SSO", "TLT", "SMH", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD'], 'params': {'eq': 'SSO', 'bond': 'TLT', 'n': 21, 'trend': 120}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 25, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly', 'crash_vol', 'scale_out'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH', 'TLT'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 131, 'risk_on': ['SMH'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': True}
    overlays = ['market_trend']
