"""Backlog idea #32737 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: add overlay market_trend; drop overlay market_trend; XLK -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32737
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: add overlay market_trend; drop overlay market_trend; XLK -> TQQQ."
    source = "Sprint 2 variation of tested idea lap_c8763b698913_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 160}
    overlays = []
