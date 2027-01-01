"""Backlog idea #371247 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + vol target exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371247
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + vol target exit."
    source = "Sprint 2 variation of tested idea lap_c9856346dadb_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "XLK", "SPY"]
    trade_symbols = ["QQQ", "TLT", "XLK"]
    params = {'eq': 'XLK', 'bond': 'TLT', 'n': 4, 'trend': 150}
    overlays = ['market_trend', 'vol_target']
