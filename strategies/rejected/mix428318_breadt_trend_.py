"""Backlog idea #428318 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_breadth_countries_200_50_tqqq_ief; ix367553_trend_and_vol.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428318
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_breadth_countries_200_50_tqqq_ief; ix367553_trend_and_vol."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "TQQQ", "IEF", "SPY", "GLD", "QQQ", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "GLD", "QQQ", "QLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'TQQQ', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ', 'QLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 31, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'long_n': 504}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
