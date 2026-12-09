"""Backlog idea #30160 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_mom_growth_126_21_k1_w; sp1_lead_lag_23504.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30160
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_mom_growth_126_21_k1_w; sp1_lead_lag_23504."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "HYG", "SHY", "SPY", "TLT"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "TLT"]
    params = {'parts': [{'family': 'xs_momentum', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'params': {'n': 126, 'skip': 21, 'top_k': 1, 'freq': 'W', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLK', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'TLT']}], 'risk_parity': True}
    overlays = []
