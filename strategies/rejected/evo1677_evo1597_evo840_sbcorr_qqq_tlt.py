"""Backlog idea #1677 (blend). Generated from research/backlog.jsonl.

60/40 QQQ/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1677
    family = "blend"
    description = "60/40 QQQ/TLT while their 63-day correlation is negative; otherwise half in each only if above its 200-day on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight)."
    source = "Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003) https://doi.org/10.3905/jfi.2003.319353"
    symbols = ["QQQ", "TLT", "SPY", "EEM", "IEF", "XLI", "XLU"]
    trade_symbols = ["QQQ", "TLT", "SPY", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT'}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = []
