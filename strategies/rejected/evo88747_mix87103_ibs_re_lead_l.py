"""Backlog idea #88747 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_18832; auto53602_lead_lag | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 88747
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_18832; auto53602_lead_lag | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "HYG", "TQQQ", "IEF", "SHY", "GLD", "SPY"]
    trade_symbols = ["QLD", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 14, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
