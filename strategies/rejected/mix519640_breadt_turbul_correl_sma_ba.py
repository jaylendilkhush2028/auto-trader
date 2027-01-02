"""Backlog idea #519640 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_breadth_industries_200_50_upro_ief; sp24_turbulence_regime_498290; auto486348_correlation_regime; g_band_tqqq_200_0p01.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519640
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_breadth_industries_200_50_upro_ief; sp24_turbulence_regime_498290; auto486348_correlation_regime; g_band_tqqq_200_0p01."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "IEF", "SPY", "IWM", "EFA", "EEM", "TQQQ", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "TLT", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'TQQQ', 'TLT'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 504, 'smooth': 1, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
