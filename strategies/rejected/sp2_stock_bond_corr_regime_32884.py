"""Backlog idea #32884 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 300 -> 600; IEF -> TLT; trend 600 -> 300.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32884
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 300 -> 600; IEF -> TLT; trend 600 -> 300."
    source = "Sprint 2 variation of tested idea lap_c62c2e01bd4b_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TLT"]
    trade_symbols = ["QQQ", "TLT", "QLD"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 300}
    overlays = ['crash_vol']
