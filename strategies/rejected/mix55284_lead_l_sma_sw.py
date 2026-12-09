"""Backlog idea #55284 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_20_tqqq_ief; g_lrs_qqq_150_qld_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55284
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_20_tqqq_ief; g_lrs_qqq_150_qld_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "IEF", "QQQ", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
