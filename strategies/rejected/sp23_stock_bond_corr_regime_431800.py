"""Backlog idea #433554 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 200 -> 160.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433554
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 200 -> 160."
    source = "Sprint 23 variation of tested idea lap_ed4956f761ec_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY"]
    trade_symbols = ["QQQ", "TLT", "TQQQ"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 160}
    overlays = ['crash_vol', 'scale_out']
