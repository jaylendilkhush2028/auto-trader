"""Backlog idea #1583 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1308_evo1267_evo934_ratio_xly_xlp_200_spy and ibs_trend_qqq_vt | network link: their monthly returns correlate +0.11, estimated blend Sharpe 1.62.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1583
    family = "blend"
    description = "Equal-risk blend of evo1308_evo1267_evo934_ratio_xly_xlp_200_spy and ibs_trend_qqq_vt | network link: their monthly returns correlate +0.11, estimated blend Sharpe 1.62."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLY", "XLP", "SPY", "IEF", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "IEF", "QQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'SPY', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['vol_target'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
