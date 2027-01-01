"""Backlog idea #374782 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend default -> 250; + scale out exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374782
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend default -> 250; + scale out exit."
    source = "Sprint 8 variation of tested idea lap_dd136c5d96ed_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 250}
    overlays = ['crash_vol', 'scale_out']
