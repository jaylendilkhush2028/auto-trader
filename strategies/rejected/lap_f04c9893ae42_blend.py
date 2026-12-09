"""Backlog idea #29922 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_lrs_qqq_150_qqq_shy; g_rsi_smh_2_20_70_200; g_ibs_xlk_0p2_0p7_3_0; c5_ov_kelly_g_lead_hyg_40_qqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29922
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_lrs_qqq_150_qqq_shy; g_rsi_smh_2_20_70_200; g_ibs_xlk_0p2_0p7_3_0; c5_ov_kelly_g_lead_hyg_40_qqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SHY", "SMH", "XLK", "HYG", "IEF"]
    trade_symbols = ["QQQ", "SHY", "SMH", "XLK", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SHY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'rsi_reversion', 'symbols': ['SMH'], 'params': {'n': 2, 'entry': 20, 'exit': 70, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 3, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
