"""Backlog idea #1903 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1256_net1250_evo937_ratio_xli_xlu_50__x_willr and ibs_plain15_idx_vt | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.68.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1903
    family = "blend"
    description = "Equal-risk blend of evo1256_net1250_evo937_ratio_xli_xlu_50__x_willr and ibs_plain15_idx_vt | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.68."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "TLT", "IWM", "DIA"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT", "IWM", "DIA"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'williams_r', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 16}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SPY', 'QQQ', 'IWM', 'DIA'], 'params': {}, 'overlays': [['vol_target', {'target': 0.15}]], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
