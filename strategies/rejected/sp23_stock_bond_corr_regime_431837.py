"""Backlog idea #433591 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 160 -> 128; SMH -> TQQQ; TQQQ -> QLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433591
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 160 -> 128; SMH -> TQQQ; TQQQ -> QLD."
    source = "Sprint 23 variation of tested idea lap_583f65dcc4c8_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "SMH", "IEF", "TQQQ", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 22, 'trend': 128}
    overlays = ['crash_vol']
