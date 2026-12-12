"""Backlog idea #325458 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p01; sp18_sma_switch_213914.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325458
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p01; sp18_sma_switch_213914."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "GLD"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'n': 250, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
