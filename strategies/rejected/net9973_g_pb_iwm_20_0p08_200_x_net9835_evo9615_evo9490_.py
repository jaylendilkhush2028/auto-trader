"""Backlog idea #9973 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_pb_iwm_20_0p08_200 and net9835_evo9615_evo9490_evo9334__x_evo9683_evo9545_g_ibs_qq | network link: their monthly returns correlate -0.04, estimated blend Sharpe 2.04.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9973
    family = "blend"
    description = "Equal-risk blend of g_pb_iwm_20_0p08_200 and net9835_evo9615_evo9490_evo9334__x_evo9683_evo9545_g_ibs_qq | network link: their monthly returns correlate -0.04, estimated blend Sharpe 2.04."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["IWM", "QQQ", "IEF", "SPY"]
    trade_symbols = ["IWM", "QQQ", "IEF"]
    params = {'parts': [{'family': 'pullback_in_trend', 'symbols': ['IWM'], 'params': {'n': 20, 'drop': 0.08, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
