"""Backlog idea #53533 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | variation: SSO -> TQQQ; IEF -> TLT; TLT -> IEF.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53533
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | variation: SSO -> TQQQ; IEF -> TLT; TLT -> IEF."
    source = "Sprint 2 variation of tested idea lap_e39a7f1da892_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "SHY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'eq': 'TQQQ', 'bond': 'IEF', 'n': 21, 'trend': 400}
    overlays = ['crash_vol']
