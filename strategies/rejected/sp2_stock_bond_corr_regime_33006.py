"""Backlog idea #33006 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: IEF -> TLT; n 5 -> 4; n 4 -> 8.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33006
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: IEF -> TLT; n 5 -> 4; n 4 -> 8."
    source = "Sprint 2 variation of tested idea lap_c62c2e01bd4b_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TLT"]
    trade_symbols = ["QQQ", "TLT", "QLD"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 8, 'trend': 300}
    overlays = ['crash_vol']
