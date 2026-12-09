"""Backlog idea #29962 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_ibs_smh_0p1_0p7_3_0; g_ratio_xli_xlu_50_xlk_ief | mutation: add overlay (half size in high-volatility markets) | mutation: blend with sp1_ibs_reversion_19920 (equal weight).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29962
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_ibs_smh_0p1_0p7_3_0; g_ratio_xli_xlu_50_xlk_ief | mutation: add overlay (half size in high-volatility markets) | mutation: blend with sp1_ibs_reversion_19920 (equal weight)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLI", "XLU", "XLK", "IEF"]
    trade_symbols = ["SMH", "XLK", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 3, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
