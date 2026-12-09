"""Backlog idea #32614 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SSO -> QLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32614
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SSO -> QLD."
    source = "Sprint 2 variation of tested idea lap_25a46365d194_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "SPY", "SSO", "TLT", "QLD"]
    trade_symbols = ["QLD", "TLT"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 100}
    overlays = ['crash_vol']
