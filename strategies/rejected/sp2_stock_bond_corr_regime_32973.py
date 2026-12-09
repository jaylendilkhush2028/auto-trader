"""Backlog idea #32973 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> QLD; n 5 -> 6.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32973
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> QLD; n 5 -> 6."
    source = "Sprint 2 variation of tested idea lap_a9cb9fff5d73_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "XLK", "IEF", "QLD"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 6, 'trend': 150}
    overlays = []
