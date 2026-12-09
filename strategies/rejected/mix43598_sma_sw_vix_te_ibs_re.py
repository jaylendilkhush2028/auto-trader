"""Backlog idea #43598 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp3_sma_switch_42151; g_vixts_tqqq_tlt_20_1p0; sp1_ibs_reversion_19161.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43598
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp3_sma_switch_42151; g_vixts_tqqq_tlt_20_1p0; sp1_ibs_reversion_19161."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "TLT", "IEF", "SHY", "GLD", "SPY", "^VIX", "^VIX3M", "SMH"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "TLT", "SMH"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'TLT', 'IEF', 'SHY', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'TQQQ', 'TLT'], 'params': {'n': 20, 'threshold': 1.0, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.36, 'exit': 0.7, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
