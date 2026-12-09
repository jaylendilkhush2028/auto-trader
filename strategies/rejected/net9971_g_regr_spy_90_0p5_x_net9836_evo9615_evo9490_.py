"""Backlog idea #9971 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_regr_spy_90_0p5 and net9836_evo9615_evo9490_evo9334__x_evo9643_g_ibs_xlk_0p2_0p | network link: their monthly returns correlate -0.09, estimated blend Sharpe 2.08.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9971
    family = "blend"
    description = "Equal-risk blend of g_regr_spy_90_0p5 and net9836_evo9615_evo9490_evo9334__x_evo9643_g_ibs_xlk_0p2_0p | network link: their monthly returns correlate -0.09, estimated blend Sharpe 2.08."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "IEF", "XLK"]
    trade_symbols = ["SPY", "QQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'regression_trend', 'symbols': ['SPY'], 'params': {'n': 90, 'min_r2': 0.5}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
