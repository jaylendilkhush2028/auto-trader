"""Backlog idea #433547 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 XLK/TLT while their 21-day correlation is negative; otherwise half in each only if above its 200-day | sprint 23 (volatility_regime) variation: XLK -> UPRO; trend 200 -> 140.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433547
    family = "stock_bond_corr_regime"
    description = "60/40 XLK/TLT while their 21-day correlation is negative; otherwise half in each only if above its 200-day | sprint 23 (volatility_regime) variation: XLK -> UPRO; trend 200 -> 140."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["XLK", "TLT", "SPY", "UPRO"]
    trade_symbols = ["UPRO", "TLT"]
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 5, 'trend': 140}
    overlays = []
