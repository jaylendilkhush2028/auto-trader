"""Backlog idea #1624 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1464_evo1411_ratio_eem_spy_200_spy and net1247_evo842_sbcorr_qqq_tlt_x_willr_spy_vt | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.62.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1624
    family = "blend"
    description = "Equal-risk blend of evo1464_evo1411_ratio_eem_spy_200_spy and net1247_evo842_sbcorr_qqq_tlt_x_willr_spy_vt | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.62."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["EEM", "SPY", "IEF", "QQQ", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["SPY", "IEF", "QQQ", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 300, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'williams_r', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
