"""Backlog idea #429987 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix373015_trend_and_vol and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.07, estimated blend Sharpe 1.89.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429987
    family = "blend"
    description = "Equal-risk blend of ix373015_trend_and_vol and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.07, estimated blend Sharpe 1.89."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "GLD", "SMH", "HYG", "SHY"]
    trade_symbols = ["SPY", "QQQ", "GLD", "SMH", "SHY"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'SMH'], 'params': {'on': 'SPY', 'trend': 175, 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['vol_target', 'atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
