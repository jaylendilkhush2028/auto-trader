"""Backlog idea #372981 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372981
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + market trend exit."
    source = "Sprint 14 variation of tested idea lap_57dddc5b71db_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "IEF", "SPY", "SMH", "DIA"]
    trade_symbols = ["DIA", "TLT"]
    params = {'eq': 'DIA', 'bond': 'TLT', 'n': 8, 'trend': 180}
    overlays = ['crash_vol', 'market_trend']
