"""Backlog idea #1952 (blend). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1952
    family = "blend"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 200-day average: hold SPY, else IEF on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "SPY", "IEF", "EEM"]
    trade_symbols = ["SPY", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend']
