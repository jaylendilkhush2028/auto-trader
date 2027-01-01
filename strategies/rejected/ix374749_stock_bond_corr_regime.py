"""Backlog idea #374749 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374749
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + kelly exit."
    source = "Sprint 2 variation of tested idea lap_c8099501211a_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "SSO", "QLD"]
    trade_symbols = ["QLD", "TLT"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 375}
    overlays = ['crash_vol', 'kelly']
