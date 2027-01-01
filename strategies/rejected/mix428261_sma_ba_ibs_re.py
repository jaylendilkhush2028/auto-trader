"""Backlog idea #428261 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p05; ix367649_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428261
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p05; ix367649_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SSO"]
    trade_symbols = ["TQQQ", "SSO"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.25, 'exit': 0.35, 'max_hold': 8, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
