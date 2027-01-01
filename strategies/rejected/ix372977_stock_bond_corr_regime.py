"""Backlog idea #372977 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 4 -> 3.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372977
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 4 -> 3."
    source = "Sprint 17 variation of tested idea lap_02b781a5cac3_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY", "IEF"]
    trade_symbols = ["QQQ", "IEF", "TQQQ"]
    params = {'eq': 'TQQQ', 'bond': 'IEF', 'n': 3, 'trend': 120}
    overlays = ['crash_vol', 'scale_out']
