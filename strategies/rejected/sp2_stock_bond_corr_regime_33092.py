"""Backlog idea #33092 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QQQ -> TQQQ; TLT -> SHY.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33092
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QQQ -> TQQQ; TLT -> SHY."
    source = "Sprint 2 variation of tested idea lap_cf55e10b2467_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "TLT", "TQQQ", "SHY"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'SHY', 'n': 5, 'trend': 150}
    overlays = []
