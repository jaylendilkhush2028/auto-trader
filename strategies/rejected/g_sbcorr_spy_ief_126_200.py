"""Backlog idea #2569 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 SPY/IEF while their 126-day correlation is negative; otherwise half in each only if above its 200-day
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2569
    family = "stock_bond_corr_regime"
    description = "60/40 SPY/IEF while their 126-day correlation is negative; otherwise half in each only if above its 200-day"
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["SPY", "IEF"]
    trade_symbols = []
    params = {'eq': 'SPY', 'bond': 'IEF', 'n': 126, 'trend': 200}
    overlays = []
