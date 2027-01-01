"""Backlog idea #374633 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 5 -> 6.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374633
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 5 -> 6."
    source = "Sprint 2 variation of tested idea lap_383df26aa9a8_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "GLD"]
    trade_symbols = []
    params = {'eq': 'QQQ', 'bond': 'GLD', 'n': 6, 'trend': 150}
    overlays = ['market_trend']
