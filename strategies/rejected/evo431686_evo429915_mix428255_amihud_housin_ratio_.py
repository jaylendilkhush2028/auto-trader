"""Backlog idea #431686 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix369334_amihud_regime; ix367669_housing_lead_regime; ix367744_ratio_regime; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431686
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix369334_amihud_regime; ix367669_housing_lead_regime; ix367744_ratio_regime; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "TQQQ", "IEF", "SSO", "ITB", "SPY", "XLF", "GLD", "EEM", "SHY", "SMH", "TLT"]
    trade_symbols = ["SSO", "IEF", "XLF", "GLD", "SMH", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'IEF', 'SSO'], 'params': {'gauge': 'DIA', 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 63, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'housing_lead_regime', 'symbols': ['ITB', 'SPY', 'XLF', 'GLD'], 'params': {'signal': 'ITB', 'base': 'SPY', 'mode': 'high', 'n': 42, 'thr': 0.3, 'confirm': 10, 'risk_on': 'XLF', 'risk_off': 'GLD', 'trend': 0, 'freq': 'M'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLF', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH', 'TLT'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 131, 'risk_on': ['SMH'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
