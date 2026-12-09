"""Backlog idea #32941 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QQQ -> UPRO; add overlay crash_vol; n 10 -> 20.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32941
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QQQ -> UPRO; add overlay crash_vol; n 10 -> 20."
    source = "Sprint 2 variation of tested idea lap_0f9c85465939_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "UPRO", "SPY"]
    trade_symbols = ["QQQ", "TLT", "UPRO"]
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 20}
    overlays = ['crash_vol']
