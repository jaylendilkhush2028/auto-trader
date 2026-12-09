"""Backlog idea #1992 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1426_evo865_ratio_iwm_spy_50_spy_mt and evo1916_evo1869_ibs_plain_idx | network link: their monthly returns correlate +0.08, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1992
    family = "blend"
    description = "Equal-risk blend of evo1426_evo865_ratio_iwm_spy_50_spy_mt and evo1916_evo1869_ibs_plain_idx | network link: their monthly returns correlate +0.08, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["IWM", "SPY", "IEF", "XLI", "XLU", "QQQ"]
    trade_symbols = ["SPY", "IEF", "QQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'IEF'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 75, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
