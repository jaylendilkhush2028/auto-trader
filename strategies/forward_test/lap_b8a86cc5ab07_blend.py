"""Backlog idea #29924 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo9727_g_lead_hyg_40_qqq_shy; g_ibs_qqq_0p1_0p7_10_0; g_mom_sectors_252_0_k1_w_abs.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29924
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo9727_g_lead_hyg_40_qqq_shy; g_ibs_qqq_0p1_0p7_10_0; g_mom_sectors_252_0_k1_w_abs."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'xs_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {'n': 252, 'skip': 0, 'top_k': 1, 'freq': 'W', 'abs_filter': True}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
