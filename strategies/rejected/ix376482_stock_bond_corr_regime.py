"""Backlog idea #376482 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 180 -> 108.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376482
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 180 -> 108."
    source = "Sprint 17 variation of tested idea lap_57dddc5b71db_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "IEF", "SPY", "SMH", "QLD"]
    trade_symbols = ["SMH", "TLT"]
    params = {'eq': 'SMH', 'bond': 'TLT', 'n': 5, 'trend': 108}
    overlays = ['crash_vol']
