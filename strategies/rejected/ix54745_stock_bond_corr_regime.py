"""Backlog idea #54745 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 200 -> 250; + crash vol exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 54745
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 200 -> 250; + crash vol exit."
    source = "Sprint 2 variation of tested idea lap_d5ac50558002_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "SMH", "QQQ", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 26, 'trend': 250}
    overlays = ['crash_vol']
