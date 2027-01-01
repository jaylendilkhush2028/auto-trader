"""Backlog idea #372875 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 21 -> 34; + vol target exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372875
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 21 -> 34; + vol target exit."
    source = "Sprint 2 variation of tested idea lap_d5ac50558002_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "SMH", "QLD"]
    trade_symbols = ["QLD", "TLT"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 34, 'trend': 200}
    overlays = ['crash_vol', 'vol_target']
