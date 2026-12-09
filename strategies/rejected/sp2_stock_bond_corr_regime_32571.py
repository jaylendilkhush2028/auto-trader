"""Backlog idea #32571 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QQQ -> TQQQ; add overlay crash_vol.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32571
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QQQ -> TQQQ; add overlay crash_vol."
    source = "Sprint 2 variation of tested idea lap_0267db973fe7_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY"]
    trade_symbols = ["QQQ", "TLT", "TQQQ"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 200}
    overlays = ['crash_vol']
