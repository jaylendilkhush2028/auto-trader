"""Backlog idea #32875 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: add overlay market_trend; n 8 -> 16; drop overlay market_trend.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32875
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: add overlay market_trend; n 8 -> 16; drop overlay market_trend."
    source = "Sprint 2 variation of tested idea lap_b2c979006849_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 16, 'trend': 200}
    overlays = ['crash_vol']
