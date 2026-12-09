"""Backlog idea #45704 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_21134; sp3_sma_band_42312.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45704
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_21134; sp3_sma_band_42312."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
