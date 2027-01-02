"""Backlog idea #507771 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp24_protective_aa_494990; auto490096_ibs_reversion; sp24_sma_switch_495039 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507771
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp24_protective_aa_494990; auto490096_ibs_reversion; sp24_sma_switch_495039 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT", "TQQQ", "UPRO", "GLD", "SPY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'TLT'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 6, 'protection': 2, 'n': 158}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'UPRO', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 219, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
