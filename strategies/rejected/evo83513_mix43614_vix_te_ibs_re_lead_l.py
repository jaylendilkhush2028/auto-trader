"""Backlog idea #83513 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_vixts_tqqq_ief_20_1p0; sp1_ibs_reversion_20804; sp1_lead_lag_24534 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83513
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_vixts_tqqq_ief_20_1p0; sp1_ibs_reversion_20804; sp1_lead_lag_24534 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "^VIX3M", "TQQQ", "IEF", "QLD", "HYG", "QQQ", "SHY", "SPY", "XLY"]
    trade_symbols = ["TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'TQQQ', 'IEF'], 'params': {'n': 20, 'threshold': 1.0, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLY', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = ['crash_vol']
