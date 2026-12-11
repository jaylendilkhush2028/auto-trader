"""Backlog idea #142945 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xli_xlu_50_tqqq_ief; sp1_ibs_reversion_21269; sp7_lead_lag_71747 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142945
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xli_xlu_50_tqqq_ief; sp1_ibs_reversion_21269; sp7_lead_lag_71747 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "IEF", "LQD", "QQQ", "TLT", "SHY", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'SPY'], 'params': {'leader': 'LQD', 'n': 330, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend']
