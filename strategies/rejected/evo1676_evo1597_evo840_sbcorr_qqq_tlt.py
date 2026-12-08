"""Backlog idea #1676 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

60/40 QQQ/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1676
    family = "stock_bond_corr_regime"
    description = "60/40 QQQ/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility)."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["QQQ", "TLT", "SPY"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'eq': 'QQQ', 'bond': 'TLT'}
    overlays = ['market_trend', 'crash_vol', 'vol_target']
