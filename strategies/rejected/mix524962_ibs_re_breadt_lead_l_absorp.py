"""Backlog idea #524962 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp25_ibs_reversion_513087; g_breadth_industries_200_50_tqqq_ief; g_lead_lqd_63_qld_shy; sp25_absorption_regime_517231.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524962
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp25_ibs_reversion_513087; g_breadth_industries_200_50_tqqq_ief; g_lead_lqd_63_qld_shy; sp25_absorption_regime_517231."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "LQD", "QLD", "SHY", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "XLU"]
    trade_symbols = ["XLK", "TQQQ", "IEF", "QLD", "SHY", "XLU"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.45, 'exit': 0.64, 'max_hold': 7, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLU'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 63, 'top': 1, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLU', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLU']}], 'risk_parity': False}
    overlays = []
