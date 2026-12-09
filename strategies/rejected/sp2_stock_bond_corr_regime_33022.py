"""Backlog idea #33022 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SMH -> UPRO.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33022
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SMH -> UPRO."
    source = "Sprint 2 variation of tested idea lap_d474efbd7cba_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SMH", "UPRO"]
    trade_symbols = ["UPRO", "TLT"]
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 21, 'trend': 150}
    overlays = ['crash_vol']
