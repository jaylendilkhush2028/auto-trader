"""Backlog idea #16729 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_band_smh_200_0p01; g_ratio_slv_gld_100_qqq_ief; g_ibs_qqq_0p1_0p8_10_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16729
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_band_smh_200_0p01; g_ratio_slv_gld_100_qqq_ief; g_ibs_qqq_0p1_0p8_10_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SLV", "GLD", "QQQ", "IEF"]
    trade_symbols = ["SMH", "QQQ", "IEF"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['SMH'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SLV', 'GLD', 'QQQ', 'IEF'], 'params': {'num': 'SLV', 'den': 'GLD', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
