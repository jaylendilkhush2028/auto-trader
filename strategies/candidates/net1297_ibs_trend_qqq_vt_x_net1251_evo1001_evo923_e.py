"""Backlog idea #1297 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ibs_trend_qqq_vt and net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.66.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1297
    family = "blend"
    description = "Equal-risk blend of ibs_trend_qqq_vt and net1251_evo1001_evo923_evo867_sb_x_evo1065_ratio_xli_xlu_20 | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.66."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["QQQ", "SPY", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': True}
    overlays = []
