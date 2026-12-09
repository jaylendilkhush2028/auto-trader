"""Backlog idea #38605 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo9521_g_ibs_qqq_0p1_0p7_10_0; c5_ov_breakeven_g_lead_hyg_40_xlk_ief; g_rs_qqq_efa_21 | mutation: blend with sp1_ibs_reversion_19920 (equal risk) | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38605
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo9521_g_ibs_qqq_0p1_0p7_10_0; c5_ov_breakeven_g_lead_hyg_40_xlk_ief; g_rs_qqq_efa_21 | mutation: blend with sp1_ibs_reversion_19920 (equal risk) | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "HYG", "XLK", "IEF", "EFA", "SPY"]
    trade_symbols = ["QQQ", "XLK", "IEF", "EFA"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'relative_strength_switch', 'symbols': ['QQQ', 'EFA'], 'params': {'a': 'QQQ', 'b': 'EFA', 'n': 21, 'freq': 'W', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
