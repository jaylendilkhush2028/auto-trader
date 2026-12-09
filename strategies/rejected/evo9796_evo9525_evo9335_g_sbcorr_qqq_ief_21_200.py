"""Backlog idea #9796 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 QQQ/IEF while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: n 21 -> 32 | mutation: n 32 -> 16 | mutation: add overlay (sized to 10% target volatility).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9796
    family = "stock_bond_corr_regime"
    description = "60/40 QQQ/IEF while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: n 21 -> 32 | mutation: n 32 -> 16 | mutation: add overlay (sized to 10% target volatility)."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["QQQ", "IEF"]
    trade_symbols = []
    params = {'eq': 'QQQ', 'bond': 'IEF', 'n': 16, 'trend': 200}
    overlays = ['vol_target']
