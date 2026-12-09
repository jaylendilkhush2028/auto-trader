"""Backlog idea #1996 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1377_evo1089_evo932_ratio_xly_xlp_200_spy and evo1864_ibs_plain_idx | network link: their monthly returns correlate +0.18, estimated blend Sharpe 1.73.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1996
    family = "blend"
    description = "Equal-risk blend of evo1377_evo1089_evo932_ratio_xly_xlp_200_spy and evo1864_ibs_plain_idx | network link: their monthly returns correlate +0.18, estimated blend Sharpe 1.73."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLY", "XLP", "SPY", "IEF", "XLI", "XLU", "QQQ", "IWM", "DIA"]
    trade_symbols = ["SPY", "IEF", "QQQ", "IWM", "DIA"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'SPY', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SPY', 'QQQ', 'IWM', 'DIA'], 'params': {}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
