"""Backlog idea #1350 (blend). Generated from research/backlog.jsonl.

60/40 SPY/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: add overlay (sized to 10% target volatility) | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1350
    family = "blend"
    description = "60/40 SPY/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: add overlay (sized to 10% target volatility) | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["SPY", "TLT", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "TLT", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'TLT'], 'params': {'eq': 'SPY', 'bond': 'TLT'}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend']
