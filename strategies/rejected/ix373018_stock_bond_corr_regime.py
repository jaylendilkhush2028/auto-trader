"""Backlog idea #373018 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 160 -> 128.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373018
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 160 -> 128."
    source = "Sprint 17 variation of tested idea lap_0f9c85465939_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "DIA", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 128}
    overlays = []
