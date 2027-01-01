"""Backlog idea #430079 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xrt_20_upro_ief; g_breadth_industries_200_50_upro_shy; ix374665_correlation_regime; ix371155_tug_of_war_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430079
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xrt_20_upro_ief; g_breadth_industries_200_50_upro_shy; ix374665_correlation_regime; ix371155_tug_of_war_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "UPRO", "IEF", "SMH", "XBI", "KRE", "XHB", "XME", "XOP", "IBB", "KBE", "ITB", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "TQQQ", "TLT", "IWM"]
    trade_symbols = ["UPRO", "IEF", "SHY", "TQQQ", "TLT", "SMH", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XRT', 'UPRO', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'IEF', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 403, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'QQQ', 'GLD', 'SMH'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 50, 'mode': 'divergence', 'ma': 200, 'thr': 0.0, 'trend': 80, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': False}
    overlays = []
