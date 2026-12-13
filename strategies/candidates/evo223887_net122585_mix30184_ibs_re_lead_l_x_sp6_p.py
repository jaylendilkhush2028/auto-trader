"""Backlog idea #223887 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30184_ibs_re_lead_l and sp6_protective_aa_63751 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.87 | mutation: add overlay (half size in high-volatility markets).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 223887
    family = "blend"
    description = "Equal-risk blend of mix30184_ibs_re_lead_l and sp6_protective_aa_63751 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.87 | mutation: add overlay (half size in high-volatility markets)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "HYG", "SHY", "SPY", "GLD", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    trade_symbols = ["QQQ", "SHY", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 2, 'n': 189}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
