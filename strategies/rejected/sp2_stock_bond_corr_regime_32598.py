"""Backlog idea #32598 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 8 -> 10; IEF -> TLT; trend 200 -> 300.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32598
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 8 -> 10; IEF -> TLT; trend 200 -> 300."
    source = "Sprint 2 variation of tested idea lap_b2c979006849_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "QLD"]
    trade_symbols = ["QLD", "TLT"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 300}
    overlays = ['crash_vol']
