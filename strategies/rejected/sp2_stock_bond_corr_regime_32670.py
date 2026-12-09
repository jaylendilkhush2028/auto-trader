"""Backlog idea #32670 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 200 -> 140; trend 140 -> 210.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32670
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 200 -> 140; trend 140 -> 210."
    source = "Sprint 2 variation of tested idea lap_b2c979006849_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 8, 'trend': 210}
    overlays = ['crash_vol']
