"""Backlog idea #9415 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1366_evo1321_evo871_sbcorr_spy_ief and evo1957_evo1921_evo1869_ibs_plain_idx | network link: their monthly returns correlate +0.08, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9415
    family = "blend"
    description = "Equal-risk blend of evo1366_evo1321_evo871_sbcorr_spy_ief and evo1957_evo1921_evo1869_ibs_plain_idx | network link: their monthly returns correlate +0.08, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "IEF", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "IEF", "QQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'n': 16}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.1}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
