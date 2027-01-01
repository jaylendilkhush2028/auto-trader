"""Backlog idea #372908 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 128 -> 77; + crash vol exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372908
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 128 -> 77; + crash vol exit."
    source = "Sprint 17 variation of tested idea lap_793d4536d0cd_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "QLD", "SPY"]
    trade_symbols = ["XLK", "TLT", "QLD"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 77}
    overlays = ['market_trend', 'vol_target', 'crash_vol']
