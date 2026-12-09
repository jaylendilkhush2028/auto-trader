"""Backlog idea #33081 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: TLT -> IEF.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33081
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: TLT -> IEF."
    source = "Sprint 2 variation of tested idea lap_8bb224d009fa_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "QLD", "IEF"]
    trade_symbols = ["QLD", "IEF"]
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 6, 'trend': 150}
    overlays = ['crash_vol']
