"""Backlog idea #533778 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp25_lead_lag_515079; g_breadth_industries_200_50_upro_ief; sp25_ratio_regime_515745; sp25_ibs_reversion_514177.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 533778
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp25_lead_lag_515079; g_breadth_industries_200_50_upro_ief; sp25_ratio_regime_515745; sp25_ibs_reversion_514177."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "XLI", "XLU", "XLK", "SHY", "SPY"]
    trade_symbols = ["TQQQ", "TLT", "UPRO", "IEF", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'TLT', 'SHY', 'SPY', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.875, 'max_hold': 16, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
