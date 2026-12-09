"""Backlog idea #43544 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22742; sp1_ibs_reversion_20423; g_vixts_tqqq_ief_1_1p0 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43544
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22742; sp1_ibs_reversion_20423; g_vixts_tqqq_ief_1_1p0 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "XLK", "^VIX", "^VIX3M", "TQQQ"]
    trade_symbols = ["QQQ", "IEF", "XLK", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'TQQQ', 'IEF'], 'params': {'n': 1, 'threshold': 1.0, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['crash_vol']
