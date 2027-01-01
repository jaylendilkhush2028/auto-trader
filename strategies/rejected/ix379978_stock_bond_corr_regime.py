"""Backlog idea #379978 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 160 -> 200.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 379978
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 160 -> 200."
    source = "Sprint 8 variation of tested idea lap_5a13c44fcb4e_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 200}
    overlays = ['market_trend']
