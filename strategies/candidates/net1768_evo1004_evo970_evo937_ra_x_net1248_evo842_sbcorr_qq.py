"""Backlog idea #1768 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1004_evo970_evo937_ratio_xli_xlu_50_qqq and net1248_evo842_sbcorr_qqq_tlt_x_stoch_spy_vt | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.60.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1768
    family = "blend"
    description = "Equal-risk blend of evo1004_evo970_evo937_ratio_xli_xlu_50_qqq and net1248_evo842_sbcorr_qqq_tlt_x_stoch_spy_vt | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.60."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB"]
    trade_symbols = ["QQQ", "IEF", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol', ['vol_target', {'target': 0.07}]], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stochastic_reversion', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
