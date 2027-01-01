"""Backlog idea #431857 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix378220_ibs_reversion; ix374749_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431857
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix378220_ibs_reversion; ix374749_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "TLT", "SPY", "SSO", "QLD"]
    trade_symbols = ["SMH", "QLD", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.135, 'exit': 0.7, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SSO', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 375}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': False}
    overlays = []
