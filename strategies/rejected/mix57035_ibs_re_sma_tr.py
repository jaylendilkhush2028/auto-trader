"""Backlog idea #57035 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp4_ibs_reversion_43506; g_sma_tqqq_150_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57035
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp4_ibs_reversion_43506; g_sma_tqqq_150_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 5, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
