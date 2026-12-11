"""Backlog idea #237830 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp11_tug_of_war_regime_133553; g_breadth_industries_200_50_upro_shy; sp10_ibs_reversion_115959; g_sma_tqqq_150_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 237830
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp11_tug_of_war_regime_133553; g_breadth_industries_200_50_upro_shy; sp10_ibs_reversion_115959; g_sma_tqqq_150_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SSO", "GLD", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "SHY", "TQQQ"]
    trade_symbols = ["SSO", "GLD", "UPRO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['QQQ', 'SSO', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'SSO', 'risk_off': 'GLD', 'n': 21, 'mode': 'smi', 'ma': 10, 'thr': 0.02, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
