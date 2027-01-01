"""Backlog idea #430100 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xrt_20_tqqq_ief; ix371102_ibs_reversion; ix372845_amihud_regime; g_breadth_industries_200_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430100
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xrt_20_tqqq_ief; ix371102_ibs_reversion; ix372845_amihud_regime; g_breadth_industries_200_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "TQQQ", "IEF", "UPRO", "IWM", "SMH", "GLD", "XBI", "KRE", "XHB", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.14, 'exit': 0.64, 'max_hold': 18, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 29, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
