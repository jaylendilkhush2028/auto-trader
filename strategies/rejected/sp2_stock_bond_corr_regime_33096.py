"""Backlog idea #33096 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 XLK/TLT while their 21-day correlation is negative; otherwise half in each only if above its 100-day | sprint 2 (volatility_regime) variation: XLK -> TQQQ; trend 150 -> 105.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33096
    family = "stock_bond_corr_regime"
    description = "60/40 XLK/TLT while their 21-day correlation is negative; otherwise half in each only if above its 100-day | sprint 2 (volatility_regime) variation: XLK -> TQQQ; trend 150 -> 105."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["XLK", "TLT", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 105}
    overlays = []
