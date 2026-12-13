"""Backlog idea #281323 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; g_sma_tqqq_250_w | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 281323
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; g_sma_tqqq_250_w | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
