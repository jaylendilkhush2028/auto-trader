"""Backlog idea #43558 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo38555_evo30007_sp1_lead_lag_21604 and sp3_trend_and_vol_42012 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.91.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43558
    family = "blend"
    description = "Equal-risk blend of evo38555_evo30007_sp1_lead_lag_21604 and sp3_trend_and_vol_42012 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.91."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "IEF", "SHY", "QQQ", "SPY", "GLD"]
    trade_symbols = ["QQQ", "IEF", "XLK", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 60, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
