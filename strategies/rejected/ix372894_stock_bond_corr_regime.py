"""Backlog idea #372894 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372894
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + kelly exit."
    source = "Sprint 17 variation of tested idea lap_d474efbd7cba_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SMH"]
    trade_symbols = ["SMH", "TLT"]
    params = {'eq': 'SMH', 'bond': 'TLT', 'n': 21, 'trend': 338}
    overlays = ['crash_vol', 'kelly']
