"""Backlog idea #519655 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_50_qld_ief; g_sma_tqqq_200_d; g_lead_hyg_63_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519655
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xhb_spy_50_qld_ief; g_sma_tqqq_200_d; g_lead_hyg_63_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "QLD", "IEF", "TQQQ", "HYG", "SHY"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
