"""Backlog idea #372970 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: + vol target exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372970
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: + vol target exit."
    source = "Sprint 2 variation of tested idea lap_25a46365d194_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "IEF", "SPY", "SSO", "TLT", "GLD", "SHY"]
    trade_symbols = ["SSO", "SHY"]
    params = {'eq': 'SSO', 'bond': 'SHY', 'n': 10, 'trend': 100}
    overlays = ['crash_vol', 'vol_target']
