"""Backlog idea #9972 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo9615_evo9490_evo9334_g_sbcorr_qqq_ief_21_200 and evo9675_evo9521_g_ibs_qqq_0p1_0p7_10_0 | network link: their monthly returns correlate +0.08, estimated blend Sharpe 2.04.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9972
    family = "blend"
    description = "Equal-risk blend of evo9615_evo9490_evo9334_g_sbcorr_qqq_ief_21_200 and evo9675_evo9521_g_ibs_qqq_0p1_0p7_10_0 | network link: their monthly returns correlate +0.08, estimated blend Sharpe 2.04."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "IEF", "SPY"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
