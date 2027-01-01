"""Backlog idea #371107 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + vol target exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371107
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + vol target exit."
    source = "Sprint 14 variation of tested idea lap_2dc7060e5364_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "UPRO", "QQQ"]
    trade_symbols = []
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 13, 'trend': 150}
    overlays = ['vol_target']
