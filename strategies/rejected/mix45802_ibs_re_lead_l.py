"""Backlog idea #45802 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20358; sp1_lead_lag_24508.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45802
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20358; sp1_lead_lag_24508."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "EEM", "QQQ", "SHY", "TLT", "GLD", "SPY", "IEF", "QLD"]
    trade_symbols = ["SMH", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.3, 'exit': 0.64, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['EEM', 'QQQ', 'SHY', 'TLT', 'GLD', 'SPY', 'IEF', 'QLD'], 'params': {'leader': 'EEM', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
