"""Backlog idea #376476 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 17 -> 10.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376476
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 17 -> 10."
    source = "Sprint 17 variation of tested idea lap_d474efbd7cba_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SMH", "GLD"]
    trade_symbols = ["SMH", "TLT"]
    params = {'eq': 'SMH', 'bond': 'TLT', 'n': 10, 'trend': 150}
    overlays = ['crash_vol']
