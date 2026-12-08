"""Backlog idea #1551 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1413_ratio_eem_spy_200_spy and lowerbb_spy_vt | network link: their monthly returns correlate +0.01, estimated blend Sharpe 1.63 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1551
    family = "blend"
    description = "Equal-risk blend of evo1413_ratio_eem_spy_200_spy and lowerbb_spy_vt | network link: their monthly returns correlate +0.01, estimated blend Sharpe 1.63 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["EEM", "SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'lower_band_touch', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
