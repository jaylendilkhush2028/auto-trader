"""Backlog idea #1432 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lowerbb_spy_vt and net1294_evo1001_evo923_evo867_sb_x_net1252_evo1108_evo1065_ | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.65.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1432
    family = "blend"
    description = "Equal-risk blend of lowerbb_spy_vt and net1294_evo1001_evo923_evo867_sb_x_net1252_evo1108_evo1065_ | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.65."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "IEF", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "IEF", "QQQ"]
    params = {'parts': [{'family': 'lower_band_touch', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
