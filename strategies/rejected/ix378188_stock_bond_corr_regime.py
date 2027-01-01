"""Backlog idea #378188 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378188
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + crash vol exit."
    source = "Sprint 11 variation of tested idea lap_0267db973fe7_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "UPRO"]
    trade_symbols = []
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 14, 'trend': 200}
    overlays = ['crash_vol']
