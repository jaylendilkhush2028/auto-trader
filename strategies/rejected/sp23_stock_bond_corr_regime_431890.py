"""Backlog idea #433644 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 200 -> 300; trend 300 -> 210; drop overlay crash_vol.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433644
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 200 -> 300; trend 300 -> 210; drop overlay crash_vol."
    source = "Sprint 23 variation of tested idea lap_ed4956f761ec_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY"]
    trade_symbols = ["QQQ", "TLT", "TQQQ"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 210}
    overlays = ['scale_out']
