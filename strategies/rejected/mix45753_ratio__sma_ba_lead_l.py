"""Backlog idea #45753 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_50_qld_ief; g_band_tqqq_200_0p05; sp1_lead_lag_23154.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45753
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_50_qld_ief; g_band_tqqq_200_0p05; sp1_lead_lag_23154."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "QLD", "IEF", "TQQQ", "HYG", "QQQ", "SPY", "GLD", "XLK"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "XLK"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'QLD', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
