"""Backlog idea #16723 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_eem_spy_50_xlk_ief; evo9715_g_lead_hyg_40_spy_ief; g_ibs_smh_0p1_0p7_5_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16723
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_eem_spy_50_xlk_ief; evo9715_g_lead_hyg_40_spy_ief; g_ibs_smh_0p1_0p7_5_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "SPY", "XLK", "IEF", "HYG", "SMH"]
    trade_symbols = ["XLK", "IEF", "SPY", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'XLK', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
