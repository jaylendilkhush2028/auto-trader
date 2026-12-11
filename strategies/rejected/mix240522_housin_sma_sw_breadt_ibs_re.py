"""Backlog idea #240522 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp20_housing_lead_regime_238806; sp12_sma_switch_143023; g_breadth_industries_200_60_tqqq_shy; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 240522
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp20_housing_lead_regime_238806; sp12_sma_switch_143023; g_breadth_industries_200_60_tqqq_shy; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XHB", "QQQ", "XLP", "SHY", "IEF", "GLD", "SMH", "XBI", "KRE", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ"]
    trade_symbols = ["QQQ", "XLP", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'housing_lead_regime', 'symbols': ['SPY', 'XHB', 'QQQ', 'XLP'], 'params': {'signal': 'XHB', 'base': 'SPY', 'mode': 'ma', 'n': 42, 'thr': 0.01, 'confirm': 1, 'risk_on': 'QQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLP']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SHY', 'IEF', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'vol_target'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
