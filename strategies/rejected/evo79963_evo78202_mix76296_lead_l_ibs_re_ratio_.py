"""Backlog idea #79963 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21755; auto57370_ibs_reversion; ix75684_ratio_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 79963
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21755; auto57370_ibs_reversion; ix75684_ratio_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TQQQ", "TLT", "XHB", "XLK", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "XLK", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.131, 'exit': 0.99, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'XLK', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['chandelier'], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
