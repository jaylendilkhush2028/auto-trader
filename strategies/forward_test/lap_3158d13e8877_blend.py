"""Backlog idea #29916 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ibs_qqq_0p1_0p7_10_0; evo9715_g_lead_hyg_40_spy_ief; g_mom_style_189_0_k1_w; g_ratio_xli_xlu_200_spy_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29916
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ibs_qqq_0p1_0p7_10_0; evo9715_g_lead_hyg_40_spy_ief; g_mom_style_189_0_k1_w; g_ratio_xli_xlu_200_spy_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "HYG", "SPY", "IEF", "IWD", "IWF", "IWN", "IWO", "MDY", "XLI", "XLU", "GLD"]
    trade_symbols = ["QQQ", "SPY", "IEF", "IWD", "IWF", "IWN", "IWO", "MDY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'xs_momentum', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'params': {'n': 189, 'skip': 0, 'top_k': 1, 'freq': 'W', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
