"""Backlog idea #29942 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_40_xlk_tlt; g_ibs_qqq_0p1_0p7_5_0 | mutation: add overlay (sized to 10% target volatility) | mutation: blend with sp1_ibs_reversion_19920 (equal weight).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29942
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_40_xlk_tlt; g_ibs_qqq_0p1_0p7_5_0 | mutation: add overlay (sized to 10% target volatility) | mutation: blend with sp1_ibs_reversion_19920 (equal weight)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "TLT", "QQQ"]
    trade_symbols = ["XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
