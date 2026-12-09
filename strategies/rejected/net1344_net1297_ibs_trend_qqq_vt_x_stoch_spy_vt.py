"""Backlog idea #1344 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net1297_ibs_trend_qqq_vt_x_net1251_evo1001_evo923_e and stoch_spy_vt | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.68.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1344
    family = "blend"
    description = "Equal-risk blend of net1297_ibs_trend_qqq_vt_x_net1251_evo1001_evo923_e and stoch_spy_vt | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.68."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["QQQ", "SPY", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stochastic_reversion', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
