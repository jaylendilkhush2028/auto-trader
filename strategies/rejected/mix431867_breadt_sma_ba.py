"""Backlog idea #431867 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix371133_breadth_regime; g_band_tqqq_200_0p05.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431867
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix371133_breadth_regime; g_band_tqqq_200_0p05."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "TQQQ"]
    trade_symbols = ["SPY", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 480, 'threshold': 0.35, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
