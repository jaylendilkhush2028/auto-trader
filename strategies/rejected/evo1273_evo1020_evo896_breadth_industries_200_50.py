"""Backlog idea #1273 (blend). Generated from research/backlog.jsonl.

Hold SPY when more than 50% of industries are above their 200-day average, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1273
    family = "blend"
    description = "Hold SPY when more than 50% of industries are above their 200-day average, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight)."
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "IEF"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol', 'vol_target'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = []
