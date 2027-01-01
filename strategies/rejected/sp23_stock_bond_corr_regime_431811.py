"""Backlog idea #433565 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: n 5 -> 10; n 10 -> 5; QQQ -> QLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433565
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: n 5 -> 10; n 10 -> 5; QQQ -> QLD."
    source = "Sprint 23 variation of tested idea lap_5a13c44fcb4e_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "TLT", "QLD"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 160}
    overlays = ['market_trend']
