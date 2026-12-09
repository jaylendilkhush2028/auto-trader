"""Backlog idea #43624 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp3_trend_and_vol_41976; sp1_lead_lag_21688.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43624
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp3_trend_and_vol_41976; sp1_lead_lag_21688."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "TQQQ", "HYG", "QQQ", "IEF"]
    trade_symbols = ["SPY", "XLK", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 200, 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 504}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 48, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
