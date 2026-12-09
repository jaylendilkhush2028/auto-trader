"""Backlog idea #16725 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ibs_qqq_0p1_0p7_5_0; g_trendvol_qqq_200_40_spy_gld; evo9708_g_lead_hyg_40_qqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16725
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ibs_qqq_0p1_0p7_5_0; g_trendvol_qqq_200_40_spy_gld; evo9708_g_lead_hyg_40_qqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SPY", "GLD", "HYG", "IEF"]
    trade_symbols = ["QQQ", "SPY", "GLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'SPY', 'GLD'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
