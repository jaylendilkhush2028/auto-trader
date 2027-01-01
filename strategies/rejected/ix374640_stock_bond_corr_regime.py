"""Backlog idea #374640 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374640
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + scale out exit."
    source = "Sprint 2 variation of tested idea lap_3744fe878bdc_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "SMH", "XLK", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 125}
    overlays = ['crash_vol', 'scale_out']
