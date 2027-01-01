"""Backlog idea #433647 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: drop overlay crash_vol; TLT -> SHY; SSO -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433647
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: drop overlay crash_vol; TLT -> SHY; SSO -> TQQQ."
    source = "Sprint 23 variation of tested idea lap_3744fe878bdc_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'eq': 'TQQQ', 'bond': 'SHY', 'n': 16, 'trend': 200}
    overlays = []
