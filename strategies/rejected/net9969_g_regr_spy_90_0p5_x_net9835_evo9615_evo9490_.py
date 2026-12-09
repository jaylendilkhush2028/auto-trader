"""Backlog idea #9969 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_regr_spy_90_0p5 and net9835_evo9615_evo9490_evo9334__x_evo9683_evo9545_g_ibs_qq | network link: their monthly returns correlate -0.08, estimated blend Sharpe 2.12.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9969
    family = "blend"
    description = "Equal-risk blend of g_regr_spy_90_0p5 and net9835_evo9615_evo9490_evo9334__x_evo9683_evo9545_g_ibs_qq | network link: their monthly returns correlate -0.08, estimated blend Sharpe 2.12."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "IEF"]
    trade_symbols = ["SPY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'regression_trend', 'symbols': ['SPY'], 'params': {'n': 90, 'min_r2': 0.5}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
