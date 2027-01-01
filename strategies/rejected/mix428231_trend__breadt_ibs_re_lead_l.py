"""Backlog idea #428231 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix367599_trend_and_vol; g_breadth_industries_200_50_tqqq_ief; ix367713_ibs_reversion; ix369306_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428231
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix367599_trend_and_vol; g_breadth_industries_200_50_tqqq_ief; ix367713_ibs_reversion; ix369306_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "HYG", "QQQ", "SHY"]
    trade_symbols = ["SPY", "GLD", "TQQQ", "IEF", "QQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 136}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 13, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 96, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
