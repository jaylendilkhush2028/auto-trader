"""Backlog idea #30073 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: c5_ov_scale_out_g_ibs_smh_0p1_0p7_5_0; g_mom_sectors_plus_252_21_k2_w_abs.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30073
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: c5_ov_scale_out_g_ibs_smh_0p1_0p7_5_0; g_mom_sectors_plus_252_21_k2_w_abs."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'xs_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SMH'], 'params': {'n': 252, 'skip': 21, 'top_k': 2, 'freq': 'W', 'abs_filter': True}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
