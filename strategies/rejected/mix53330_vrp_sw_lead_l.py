"""Backlog idea #53330 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: c5_vrp_switch_tqqq_ief_tqqq_ief; sp1_lead_lag_24541.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53330
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: c5_vrp_switch_tqqq_ief_tqqq_ief; sp1_lead_lag_24541."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "SPY", "TQQQ", "IEF", "HYG", "XLK", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'IEF'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 80, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
