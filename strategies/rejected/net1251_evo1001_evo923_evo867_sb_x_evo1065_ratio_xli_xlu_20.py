"""Backlog idea #1251 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1001_evo923_evo867_sbcorr_spy_ief and evo1065_ratio_xli_xlu_200_spy | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.56.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1251
    family = "blend"
    description = "Equal-risk blend of evo1001_evo923_evo867_sbcorr_spy_ief and evo1065_ratio_xli_xlu_200_spy | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.56."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["SPY", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': True}
    overlays = []
