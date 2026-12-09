"""Backlog idea #45807 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23671; sp1_ibs_reversion_20056.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45807
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23671; sp1_ibs_reversion_20056."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "UPRO", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'UPRO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
