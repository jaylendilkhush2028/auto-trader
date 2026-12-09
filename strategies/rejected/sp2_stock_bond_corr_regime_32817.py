"""Backlog idea #32817 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 5 -> 4; TLT -> SHY; QQQ -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32817
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 5 -> 4; TLT -> SHY; QQQ -> TQQQ."
    source = "Sprint 2 variation of tested idea lap_f187acfd1625_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "TLT", "SHY", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'SHY', 'n': 4, 'trend': 200}
    overlays = []
