"""Backlog idea #1620 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1360_evo1330_evo874_sbcorr_spy_tlt and ibs_trend_qqq_vt | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.62.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1620
    family = "blend"
    description = "Equal-risk blend of evo1360_evo1330_evo874_sbcorr_spy_tlt and ibs_trend_qqq_vt | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.62."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "TLT", "IEF", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "TLT", "IEF", "QQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'TLT'], 'params': {'eq': 'SPY', 'bond': 'TLT', 'trend': 100}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
