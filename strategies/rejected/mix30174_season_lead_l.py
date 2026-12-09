"""Backlog idea #30174 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_season_xlk_ief_oct_jul; sp1_lead_lag_23355.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30174
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_season_xlk_ief_oct_jul; sp1_lead_lag_23355."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "IEF", "HYG", "TLT", "SPY", "TQQQ"]
    trade_symbols = ["XLK", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'seasonal_switch', 'symbols': ['XLK', 'IEF'], 'params': {'risky': ['XLK'], 'safe': ['IEF'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
