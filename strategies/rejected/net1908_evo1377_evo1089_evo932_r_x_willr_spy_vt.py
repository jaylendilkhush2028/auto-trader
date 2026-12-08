"""Backlog idea #1908 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1377_evo1089_evo932_ratio_xly_xlp_200_spy and willr_spy_vt | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.60.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1908
    family = "blend"
    description = "Equal-risk blend of evo1377_evo1089_evo932_ratio_xly_xlp_200_spy and willr_spy_vt | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.60."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLY", "XLP", "SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'SPY', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'williams_r', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
