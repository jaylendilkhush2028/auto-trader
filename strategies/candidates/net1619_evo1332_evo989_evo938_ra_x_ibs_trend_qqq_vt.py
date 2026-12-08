"""Backlog idea #1619 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo1332_evo989_evo938_ratio_xli_xlu_50_qqq and ibs_trend_qqq_vt | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.62.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1619
    family = "blend"
    description = "Equal-risk blend of evo1332_evo989_evo938_ratio_xli_xlu_50_qqq and ibs_trend_qqq_vt | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.62."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY"]
    trade_symbols = ["QQQ", "IEF", "SPY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 75, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
