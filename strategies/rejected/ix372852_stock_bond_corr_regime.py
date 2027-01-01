"""Backlog idea #372852 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 280 -> 224.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372852
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 280 -> 224."
    source = "Sprint 2 variation of tested idea lap_76a0282aa404_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT"]
    trade_symbols = []
    params = {'eq': 'QQQ', 'bond': 'TLT', 'n': 8, 'trend': 224}
    overlays = ['market_trend']
