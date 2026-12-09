"""Backlog idea #1495 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lowerbb_spy_vt and net1434_evo962_evo920_evo867_sbc_x_net1252_evo1108_evo1065_ | network link: their monthly returns correlate +0.07, estimated blend Sharpe 1.64.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1495
    family = "blend"
    description = "Equal-risk blend of lowerbb_spy_vt and net1434_evo962_evo920_evo867_sbc_x_net1252_evo1108_evo1065_ | network link: their monthly returns correlate +0.07, estimated blend Sharpe 1.64."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "IEF", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "IEF", "QQQ"]
    params = {'parts': [{'family': 'lower_band_touch', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'n': 48}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
