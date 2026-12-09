"""Backlog idea #1382 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lowerbb_spy_vt and net1297_ibs_trend_qqq_vt_x_net1251_evo1001_evo923_e | network link: their monthly returns correlate +0.06, estimated blend Sharpe 1.68.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1382
    family = "blend"
    description = "Equal-risk blend of lowerbb_spy_vt and net1297_ibs_trend_qqq_vt_x_net1251_evo1001_evo923_e | network link: their monthly returns correlate +0.06, estimated blend Sharpe 1.68."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'lower_band_touch', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': True}
    overlays = []
