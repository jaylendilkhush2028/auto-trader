"""Backlog idea #30204 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21979; g_lrs_qqq_150_qqq_tlt; sp1_ibs_reversion_20837.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30204
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21979; g_lrs_qqq_150_qqq_tlt; sp1_ibs_reversion_20837."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SPY", "IEF", "QQQ", "TLT", "SMH"]
    trade_symbols = ["XLK", "IEF", "QQQ", "TLT", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'IEF'], 'params': {'leader': 'LQD', 'n': 152, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.25, 'exit': 0.35, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
