"""Backlog idea #32570 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SMH -> TQQQ; IEF -> SHY; SHY -> IEF.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32570
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: SMH -> TQQQ; IEF -> SHY; SHY -> IEF."
    source = "Sprint 2 variation of tested idea lap_2e8598157cf7_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SMH", "IEF", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'eq': 'TQQQ', 'bond': 'IEF', 'trend': 210}
    overlays = ['crash_vol']
