"""Backlog idea #9302 (blend). Generated from research/backlog.jsonl.

Hold SPY when high-yield credit rose over the last 20 days, else SHY on  | mutation: add overlay (half size in high-volatility markets) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9302
    family = "blend"
    description = "Hold SPY when high-yield credit rose over the last 20 days, else SHY on  | mutation: add overlay (half size in high-volatility markets) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "SPY", "SHY", "EEM", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "SHY", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend']
