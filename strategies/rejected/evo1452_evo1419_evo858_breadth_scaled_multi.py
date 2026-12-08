"""Backlog idea #1452 (blend). Generated from research/backlog.jsonl.

SPY weight = share of multi above their 200-day (in quarter steps), the rest in IEF on  | mutation: n 200 -> 100 | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1452
    family = "blend"
    description = "SPY weight = share of multi above their 200-day (in quarter steps), the rest in IEF on  | mutation: n 200 -> 100 | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "IEF"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend']
