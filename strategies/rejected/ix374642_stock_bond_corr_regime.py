"""Backlog idea #374642 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 200 -> 160.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374642
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 200 -> 160."
    source = "Sprint 14 variation of tested idea lap_a9c9d8964036_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "SSO", "QQQ", "SMH"]
    trade_symbols = ["SMH", "TLT"]
    params = {'eq': 'SMH', 'bond': 'TLT', 'n': 8, 'trend': 160}
    overlays = ['market_trend']
