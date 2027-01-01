"""Backlog idea #433526 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: add overlay crash_vol; trend 150 -> 225; QQQ -> UPRO.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433526
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: add overlay crash_vol; trend 150 -> 225; QQQ -> UPRO."
    source = "Sprint 23 variation of tested idea lap_cf55e10b2467_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "TLT", "SPY", "UPRO"]
    trade_symbols = ["UPRO", "IEF", "TLT"]
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 5, 'trend': 225}
    overlays = ['crash_vol']
