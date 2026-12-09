"""Backlog idea #16728 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_ratio_xli_xlu_200_qqq_shy; evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16728
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_ratio_xli_xlu_200_qqq_shy; evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "SMH"]
    trade_symbols = ["QQQ", "SHY", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
