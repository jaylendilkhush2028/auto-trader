"""Backlog idea #372922 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 200 -> 160; + atr size exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372922
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 200 -> 160; + atr size exit."
    source = "Sprint 17 variation of tested idea lap_a9c9d8964036_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "SSO", "QQQ", "GLD", "QLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'eq': 'QLD', 'bond': 'GLD', 'n': 12, 'trend': 160}
    overlays = ['atr_size']
