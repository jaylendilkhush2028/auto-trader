"""Backlog idea #32915 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 15 -> 30; SSO -> QLD; n 30 -> 15.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32915
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 15 -> 30; SSO -> QLD; n 30 -> 15."
    source = "Sprint 2 variation of tested idea lap_946f54786e59_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "SSO", "SPY", "QLD"]
    trade_symbols = ["QQQ", "IEF", "QLD"]
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 15, 'trend': 200}
    overlays = ['crash_vol']
