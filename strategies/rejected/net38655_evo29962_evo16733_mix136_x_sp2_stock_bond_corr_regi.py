"""Backlog idea #38655 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo29962_evo16733_mix13645_ibs_re_ratio_ and sp2_stock_bond_corr_regime_32704 | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.94.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38655
    family = "blend"
    description = "Equal-risk blend of evo29962_evo16733_mix13645_ibs_re_ratio_ and sp2_stock_bond_corr_regime_32704 | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.94."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "XLI", "XLU", "XLK", "IEF", "QQQ", "TLT", "SPY"]
    trade_symbols = ["SMH", "XLK", "IEF", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 3, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'IEF', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 160}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'IEF']}], 'risk_parity': True}
    overlays = []
