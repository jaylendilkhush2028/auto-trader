"""Backlog idea #431830 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_band_tqqq_200_0p05; g_breadth_industries_200_50_tqqq_ief; ix378220_ibs_reversion; ix378205_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431830
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_band_tqqq_200_0p05; g_breadth_industries_200_50_tqqq_ief; ix378220_ibs_reversion; ix378205_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "XLU", "UPRO", "SHY", "XLK", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.135, 'exit': 0.7, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY', 'TQQQ', 'SMH'], 'params': {'leader': 'XLU', 'n': 13, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = []
