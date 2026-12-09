"""Backlog idea #9701 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_pb_iwm_20_0p08_200 and net9417_evo1916_evo1869_ibs_plai_x_net1251_evo1001_evo923_e | network link: their monthly returns correlate -0.09, estimated blend Sharpe 2.03.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9701
    family = "blend"
    description = "Equal-risk blend of g_pb_iwm_20_0p08_200 and net9417_evo1916_evo1869_ibs_plai_x_net1251_evo1001_evo923_e | network link: their monthly returns correlate -0.09, estimated blend Sharpe 2.03."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["IWM", "QQQ", "SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["IWM", "QQQ", "SPY", "IEF"]
    params = {'parts': [{'family': 'pullback_in_trend', 'symbols': ['IWM'], 'params': {'n': 20, 'drop': 0.08, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': True}
    overlays = []
