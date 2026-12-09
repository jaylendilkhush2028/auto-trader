"""Backlog idea #32766 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 5 -> 4; IEF -> TLT; QLD -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32766
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 5 -> 4; IEF -> TLT; QLD -> TQQQ."
    source = "Sprint 2 variation of tested idea lap_c62c2e01bd4b_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TLT", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "TQQQ"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 300}
    overlays = ['crash_vol']
