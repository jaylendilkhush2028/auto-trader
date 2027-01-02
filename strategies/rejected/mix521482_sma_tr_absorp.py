"""Backlog idea #521482 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_sma_tqqq_200_d; sp25_absorption_regime_517340.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521482
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_sma_tqqq_200_d; sp25_absorption_regime_517340."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "XLP"]
    trade_symbols = ["TQQQ", "XLP"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLP'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 252, 'top': 2, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLP']}], 'risk_parity': True}
    overlays = []
