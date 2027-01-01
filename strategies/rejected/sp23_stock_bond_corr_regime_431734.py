"""Backlog idea #433488 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: drop overlay crash_vol; IEF -> GLD; SMH -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433488
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: drop overlay crash_vol; IEF -> GLD; SMH -> TQQQ."
    source = "Sprint 23 variation of tested idea lap_2a8155a593ff_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TQQQ", "SMH", "GLD"]
    trade_symbols = ["QQQ", "GLD", "TQQQ"]
    params = {'eq': 'TQQQ', 'bond': 'GLD', 'n': 6, 'trend': 300}
    overlays = []
