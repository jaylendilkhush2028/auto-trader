"""Backlog idea #234686 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp5_correlation_regime_50218; g_breadth_industries_200_50_tqqq_shy; g_lead_xrt_20_upro_ief; g_ratio_xly_xlp_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234686
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp5_correlation_regime_50218; g_breadth_industries_200_50_tqqq_shy; g_lead_xrt_20_upro_ief; g_ratio_xly_xlp_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SHY", "UPRO"]
    trade_symbols = ["TQQQ", "GLD", "SHY", "UPRO", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['XRT', 'UPRO', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
