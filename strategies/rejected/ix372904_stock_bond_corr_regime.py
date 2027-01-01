"""Backlog idea #372904 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 125 -> 156; + breakeven exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372904
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 125 -> 156; + breakeven exit."
    source = "Sprint 17 variation of tested idea lap_0267db973fe7_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT"]
    trade_symbols = []
    params = {'eq': 'QQQ', 'bond': 'TLT', 'n': 11, 'trend': 156}
    overlays = ['breakeven']
