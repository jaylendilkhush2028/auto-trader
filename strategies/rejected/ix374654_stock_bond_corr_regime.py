"""Backlog idea #374654 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 10 -> 12.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374654
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 10 -> 12."
    source = "Sprint 17 variation of tested idea lap_439478111ebe_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "DIA", "SPY"]
    trade_symbols = ["QQQ", "TLT", "DIA"]
    params = {'eq': 'DIA', 'bond': 'TLT', 'n': 12, 'trend': 144}
    overlays = ['crash_vol']
