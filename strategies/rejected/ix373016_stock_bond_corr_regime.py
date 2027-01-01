"""Backlog idea #373016 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 150 -> 90; + crash vol exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373016
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 150 -> 90; + crash vol exit."
    source = "Sprint 2 variation of tested idea lap_2dc7060e5364_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "IEF", "QLD"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 9, 'trend': 90}
    overlays = ['crash_vol']
