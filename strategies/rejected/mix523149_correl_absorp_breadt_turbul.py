"""Backlog idea #523149 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo505975_evo493729_auto486348_correlation_regime; sp25_absorption_regime_517231; g_breadth_industries_200_60_tqqq_ief; sp24_turbulence_regime_498383.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523149
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo505975_evo493729_auto486348_correlation_regime; sp25_absorption_regime_517231; g_breadth_industries_200_60_tqqq_ief; sp24_turbulence_regime_498383."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "SPY", "EFA", "EEM", "TLT", "DBC", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["TQQQ", "GLD", "XLU", "IEF", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLU'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 63, 'top': 1, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLU', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLU']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'SMH', 'IEF'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 504, 'smooth': 21, 'rank_n': 252, 'off_q': 0.9, 'on_q': 0.7, 'risk_on': 'SMH', 'risk_off': 'IEF', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
