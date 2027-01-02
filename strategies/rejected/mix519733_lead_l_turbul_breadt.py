"""Backlog idea #519733 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_63_qld_shy; sp24_turbulence_regime_498199; g_breadth_industries_200_60_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519733
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_63_qld_shy; sp24_turbulence_regime_498199; g_breadth_industries_200_60_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "SHY", "SPY", "TLT", "GLD", "UPRO", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF"]
    trade_symbols = ["QLD", "SHY", "UPRO", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'UPRO', 'SHY'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 126, 'smooth': 1, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'UPRO', 'risk_off': 'SHY', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
