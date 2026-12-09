"""Backlog idea #1150 (blend). Generated from research/backlog.jsonl.

60/40 SPY/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: blend with ibs_sectors_vt (equal weight) | mutation: blend with evo948_evo911_evo839_sbcorr_qqq_tlt (equal weight).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1150
    family = "blend"
    description = "60/40 SPY/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: blend with ibs_sectors_vt (equal weight) | mutation: blend with evo948_evo911_evo839_sbcorr_qqq_tlt (equal weight)."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["SPY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["SPY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'TLT'], 'params': {'eq': 'SPY', 'bond': 'TLT'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 16}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
