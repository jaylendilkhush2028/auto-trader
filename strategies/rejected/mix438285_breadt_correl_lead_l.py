"""Backlog idea #438285 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_upro_shy; sp23_correlation_regime_432048; ix379953_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438285
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_upro_shy; sp23_correlation_regime_432048; ix379953_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "LQD", "QQQ"]
    trade_symbols = ["UPRO", "SHY", "IEF", "SMH"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 160, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'SMH'], 'params': {'leader': 'LQD', 'n': 47, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
