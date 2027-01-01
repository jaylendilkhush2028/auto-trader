"""Backlog idea #429949 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix369398_ibs_reversion; g_ddc_tqqq_8_20 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429949
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix369398_ibs_reversion; g_ddc_tqqq_8_20 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TQQQ", "SPY"]
    trade_symbols = ["XLK", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.08, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
