"""Backlog idea #43701 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp3_sma_switch_42179; g_lead_hyg_20_qld_shy; auto13951_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43701
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp3_sma_switch_42179; g_lead_hyg_20_qld_shy; auto13951_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SHY", "QLD", "TLT", "HYG", "XLI", "XLU", "UPRO", "TQQQ"]
    trade_symbols = ["QLD", "GLD", "SHY", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SHY', 'QLD', 'TLT'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'UPRO', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 70, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
