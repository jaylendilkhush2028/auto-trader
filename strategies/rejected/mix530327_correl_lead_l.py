"""Backlog idea #530327 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix469364_correlation_regime; sp25_lead_lag_514593.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530327
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix469364_correlation_regime; sp25_lead_lag_514593."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "TQQQ", "UPRO", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "XLK", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 13, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY', 'TQQQ'], 'params': {'leader': 'XLU', 'n': 32, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': False}
    overlays = []
