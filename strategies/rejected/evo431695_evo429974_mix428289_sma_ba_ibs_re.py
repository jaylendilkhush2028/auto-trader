"""Backlog idea #431695 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix369349_sma_band; sp16_ibs_reversion_188374 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431695
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix369349_sma_band; sp16_ibs_reversion_188374 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TQQQ", "SPY"]
    trade_symbols = ["XLK", "TQQQ"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['XLK'], 'params': {'n': 140, 'band': 0.006}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
