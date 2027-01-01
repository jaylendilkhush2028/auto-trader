"""Backlog idea #431691 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; ix372936_amihud_regime; ix371170_breadth_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431691
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; ix372936_amihud_regime; ix371170_breadth_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "SMH", "SHY", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "SMH", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 4, 'lookback': 252, 'q': 0.6, 'mode': 'avoid', 'trend': 50, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.4, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = ['market_trend']
