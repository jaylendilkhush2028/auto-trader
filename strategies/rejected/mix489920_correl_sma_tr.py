"""Backlog idea #489920 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix420521_correlation_regime; g_sma_tqqq_200_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 489920
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix420521_correlation_regime; g_sma_tqqq_200_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "UPRO", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'UPRO', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 17, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
