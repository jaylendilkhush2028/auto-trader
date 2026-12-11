"""Backlog idea #237823 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_ddc_tqqq_15_20; g_band_tqqq_200_0p05.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 237823
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_ddc_tqqq_15_20; g_band_tqqq_200_0p05."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
