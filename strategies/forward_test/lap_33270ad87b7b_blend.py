"""Backlog idea #16724 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: evo9708_g_lead_hyg_40_qqq_ief; evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16724
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: evo9708_g_lead_hyg_40_qqq_ief; evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH"]
    trade_symbols = ["QQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
