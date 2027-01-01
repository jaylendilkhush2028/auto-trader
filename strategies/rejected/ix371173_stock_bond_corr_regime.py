"""Backlog idea #371173 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + atr size exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371173
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + atr size exit."
    source = "Sprint 20 variation of tested idea lap_e39a7f1da892_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SSO"]
    trade_symbols = ["SSO", "TLT"]
    params = {'eq': 'SSO', 'bond': 'TLT', 'n': 34, 'trend': 400}
    overlays = ['crash_vol', 'atr_size']
