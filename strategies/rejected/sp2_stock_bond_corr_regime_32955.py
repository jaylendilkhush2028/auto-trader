"""Backlog idea #32955 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SSO -> UPRO.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32955
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SSO -> UPRO."
    source = "Sprint 2 variation of tested idea lap_946f54786e59_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "SSO", "SPY", "UPRO"]
    trade_symbols = ["QQQ", "IEF", "UPRO"]
    params = {'eq': 'UPRO', 'bond': 'IEF', 'n': 15, 'trend': 200}
    overlays = ['crash_vol']
