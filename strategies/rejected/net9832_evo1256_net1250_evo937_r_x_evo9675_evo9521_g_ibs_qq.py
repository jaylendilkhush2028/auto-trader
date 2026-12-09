"""Backlog idea #9832 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1256_net1250_evo937_ratio_xli_xlu_50__x_willr and evo9675_evo9521_g_ibs_qqq_0p1_0p7_10_0 | network link: their monthly returns correlate +0.14, estimated blend Sharpe 2.08.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9832
    family = "blend"
    description = "Equal-risk blend of evo1256_net1250_evo937_ratio_xli_xlu_50__x_willr and evo9675_evo9521_g_ibs_qqq_0p1_0p7_10_0 | network link: their monthly returns correlate +0.14, estimated blend Sharpe 2.08."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "TLT"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'williams_r', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 16}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
