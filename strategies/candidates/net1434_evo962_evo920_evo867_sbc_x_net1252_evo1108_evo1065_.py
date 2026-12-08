"""Backlog idea #1434 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo962_evo920_evo867_sbcorr_spy_ief and net1252_evo1108_evo1065_ratio_xl_x_ibs_trend_qqq_vt | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.62.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1434
    family = "blend"
    description = "Equal-risk blend of evo962_evo920_evo867_sbcorr_spy_ief and net1252_evo1108_evo1065_ratio_xl_x_ibs_trend_qqq_vt | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.62."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "IEF", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "IEF", "QQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'n': 48}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
