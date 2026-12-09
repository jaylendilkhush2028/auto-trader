"""Backlog idea #33029 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QLD -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33029
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: QLD -> TQQQ."
    source = "Sprint 2 variation of tested idea lap_c62c2e01bd4b_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TQQQ"]
    trade_symbols = ["QQQ", "IEF", "TQQQ"]
    params = {'eq': 'TQQQ', 'bond': 'IEF', 'n': 5, 'trend': 300}
    overlays = ['crash_vol']
