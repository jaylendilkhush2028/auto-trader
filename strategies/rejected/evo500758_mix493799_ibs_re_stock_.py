"""Backlog idea #500758 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto490143_ibs_reversion; auto490102_stock_bond_corr_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500758
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto490143_ibs_reversion; auto490102_stock_bond_corr_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "IEF", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'GLD'], 'params': {'eq': 'QLD', 'bond': 'GLD', 'n': 6, 'trend': 135}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD', 'QLD']}], 'risk_parity': False}
    overlays = ['market_trend']
