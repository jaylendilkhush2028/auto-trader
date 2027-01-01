"""Backlog idea #428179 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix358774_lead_lag; sp13_ibs_reversion_154269; g_ratio_xhb_spy_200_qld_ief | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428179
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix358774_lead_lag; sp13_ibs_reversion_154269; g_ratio_xhb_spy_200_qld_ief | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "QQQ", "TQQQ", "XHB", "SPY", "QLD", "IEF"]
    trade_symbols = ["QQQ", "SHY", "TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 14, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven', 'chandelier'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend', 'crash_vol']
