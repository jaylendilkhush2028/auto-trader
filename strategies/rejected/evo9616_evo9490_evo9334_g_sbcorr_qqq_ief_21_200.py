"""Backlog idea #9616 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 QQQ/IEF while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: n 21 -> 10 | mutation: n 10 -> 5 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9616
    family = "stock_bond_corr_regime"
    description = "60/40 QQQ/IEF while their 21-day correlation is negative; otherwise half in each only if above its 200-day | mutation: n 21 -> 10 | mutation: n 10 -> 5 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["QQQ", "IEF", "SPY"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}
    overlays = ['market_trend']
