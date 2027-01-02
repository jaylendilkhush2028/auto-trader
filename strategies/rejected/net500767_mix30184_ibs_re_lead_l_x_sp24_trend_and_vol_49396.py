"""Backlog idea #500767 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30184_ibs_re_lead_l and sp24_trend_and_vol_493969 | network link: their monthly returns correlate +0.02, estimated blend Sharpe 2.01.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500767
    family = "blend"
    description = "Equal-risk blend of mix30184_ibs_re_lead_l and sp24_trend_and_vol_493969 | network link: their monthly returns correlate +0.02, estimated blend Sharpe 2.01."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "HYG", "SHY", "SPY", "GLD", "QLD"]
    trade_symbols = ["QQQ", "SHY", "SPY", "GLD", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 120, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['atr_size', 'vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
