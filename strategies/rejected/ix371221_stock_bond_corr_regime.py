"""Backlog idea #371221 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371221
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + kelly exit."
    source = "Sprint 14 variation of tested idea lap_015678a93960_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH", "SPY", "QLD"]
    trade_symbols = ["QQQ", "TLT", "XLK", "IEF", "QLD"]
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 5, 'trend': 200}
    overlays = ['vol_target', 'market_trend', 'kelly']
