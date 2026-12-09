"""Backlog idea #30167 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_ratio_slv_gld_100_xlk_gld; sp1_lead_lag_21621.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30167
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_ratio_slv_gld_100_xlk_gld; sp1_lead_lag_21621."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SLV", "GLD", "XLK", "HYG", "TLT", "SPY", "SHY"]
    trade_symbols = ["XLK", "GLD", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SLV', 'GLD', 'XLK'], 'params': {'num': 'SLV', 'den': 'GLD', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'TLT']}], 'risk_parity': True}
    overlays = []
