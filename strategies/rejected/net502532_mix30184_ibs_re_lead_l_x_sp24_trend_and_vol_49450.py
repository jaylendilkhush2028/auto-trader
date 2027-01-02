"""Backlog idea #502532 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30184_ibs_re_lead_l and sp24_trend_and_vol_494504 | network link: their monthly returns correlate +0.05, estimated blend Sharpe 1.92.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502532
    family = "blend"
    description = "Equal-risk blend of mix30184_ibs_re_lead_l and sp24_trend_and_vol_494504 | network link: their monthly returns correlate +0.05, estimated blend Sharpe 1.92."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "HYG", "SHY", "SPY", "GLD", "TQQQ"]
    trade_symbols = ["QQQ", "SHY", "SPY", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 32, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 198}, 'overlays': ['crash_vol', 'atr_size', 'market_trend', 'vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
