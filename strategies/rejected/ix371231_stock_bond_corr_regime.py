"""Backlog idea #371231 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 10 -> 16; + crash vol exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371231
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 10 -> 16; + crash vol exit."
    source = "Sprint 17 variation of tested idea lap_0f9c85465939_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT"]
    trade_symbols = []
    params = {'eq': 'QQQ', 'bond': 'TLT', 'n': 16, 'trend': 140}
    overlays = ['vol_target', 'crash_vol']
