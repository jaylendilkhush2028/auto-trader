"""Backlog idea #43565 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp3_trend_and_vol_42028; sp1_correlation_regime_28347; ix38986_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43565
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp3_trend_and_vol_42028; sp1_correlation_regime_28347; ix38986_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "EEM", "TQQQ", "IEF"]
    trade_symbols = ["SPY", "QQQ", "GLD", "QLD", "UPRO", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 140, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'long_n': 403}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'lead_lag', 'symbols': ['EEM', 'TQQQ', 'IEF'], 'params': {'leader': 'EEM', 'n': 38, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
