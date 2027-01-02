"""Backlog idea #519730 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; sp24_turbulence_regime_498287.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519730
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; sp24_turbulence_regime_498287."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "XLK", "XLU"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "XLU"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'XLK', 'XLU'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 126, 'smooth': 5, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'XLK', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLU']}], 'risk_parity': False}
    overlays = []
