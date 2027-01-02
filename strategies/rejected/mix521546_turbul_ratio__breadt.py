"""Backlog idea #521546 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp24_turbulence_regime_498260; g_ratio_xly_xlp_200_tqqq_ief; g_breadth_industries_200_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521546
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp24_turbulence_regime_498260; g_ratio_xly_xlp_200_tqqq_ief; g_breadth_industries_200_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "UPRO", "XLU", "XLY", "XLP", "TQQQ", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SHY"]
    trade_symbols = ["UPRO", "XLU", "TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'UPRO', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 126, 'smooth': 21, 'rank_n': 756, 'off_q': 0.75, 'on_q': 0.55, 'risk_on': 'UPRO', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'XLU']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
