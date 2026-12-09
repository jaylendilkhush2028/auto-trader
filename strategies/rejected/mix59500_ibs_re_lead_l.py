"""Backlog idea #59500 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto57393_ibs_reversion; sp1_lead_lag_22421.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59500
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto57393_ibs_reversion; sp1_lead_lag_22421."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "XLK", "IEF", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.28, 'exit': 0.64, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
