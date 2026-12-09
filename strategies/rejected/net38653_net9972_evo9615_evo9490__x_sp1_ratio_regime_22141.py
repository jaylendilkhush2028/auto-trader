"""Backlog idea #38653 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net9972_evo9615_evo9490_evo9334__x_evo9675_evo9521_g_ibs_qq and sp1_ratio_regime_22141 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.96.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38653
    family = "blend"
    description = "Equal-risk blend of net9972_evo9615_evo9490_evo9334__x_evo9675_evo9521_g_ibs_qq and sp1_ratio_regime_22141 | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.96."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "IEF", "SPY", "XLI", "XLU", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SPY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
