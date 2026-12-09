"""Backlog idea #8351 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 QLD/IEF while their 63-day correlation is negative; otherwise half in each only if above its 200-day
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8351
    family = "stock_bond_corr_regime"
    description = "60/40 QLD/IEF while their 63-day correlation is negative; otherwise half in each only if above its 200-day"
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["QLD", "IEF"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'IEF', 'n': 63, 'trend': 200}
    overlays = []
