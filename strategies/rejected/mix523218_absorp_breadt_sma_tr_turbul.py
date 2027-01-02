"""Backlog idea #523218 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp25_absorption_regime_517231; g_breadth_industries_200_50_tqqq_shy; g_sma_tqqq_250_w; sp24_turbulence_regime_498255.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523218
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp25_absorption_regime_517231; g_breadth_industries_200_50_tqqq_shy; g_sma_tqqq_250_w; sp24_turbulence_regime_498255."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "TQQQ", "XLU", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SHY"]
    trade_symbols = ["TQQQ", "XLU", "SHY", "GLD"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLU'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 63, 'top': 1, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLU', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLU']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 504, 'smooth': 21, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.8, 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
