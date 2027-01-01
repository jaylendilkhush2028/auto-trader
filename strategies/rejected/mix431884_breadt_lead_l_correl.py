"""Backlog idea #431884 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; ix371234_lead_lag; ix371225_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431884
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; ix371234_lead_lag; ix371225_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "HYG", "XLK", "SPY", "TLT", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 45, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 353, 'q': 0.875, 'trend': 225, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': False}
    overlays = []
