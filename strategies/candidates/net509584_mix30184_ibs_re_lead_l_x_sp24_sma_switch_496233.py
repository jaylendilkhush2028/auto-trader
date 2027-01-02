"""Backlog idea #509584 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30184_ibs_re_lead_l and sp24_sma_switch_496233 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.86.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 509584
    family = "blend"
    description = "Equal-risk blend of mix30184_ibs_re_lead_l and sp24_sma_switch_496233 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.86."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "HYG", "SHY", "SPY", "GLD"]
    trade_symbols = ["QQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'n': 225, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['vol_target', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
