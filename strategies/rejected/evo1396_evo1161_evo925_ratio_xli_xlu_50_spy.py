"""Backlog idea #1396 (blend). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold SPY, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 50 -> 25 | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1396
    family = "blend"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold SPY, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: n 50 -> 25 | mutation: blend with net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 (equal weight)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 25, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = []
