"""Backlog idea #433729 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: SMH -> SSO; SSO -> TQQQ; trend 400 -> 800.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433729
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: SMH -> SSO; SSO -> TQQQ; trend 400 -> 800."
    source = "Sprint 23 variation of tested idea lap_a6615ffc2fbc_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "GLD", "SMH", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 800}
    overlays = ['crash_vol']
