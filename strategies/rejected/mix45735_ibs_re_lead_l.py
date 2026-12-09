"""Backlog idea #45735 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: evo9734_g_ibs_smh_0p1_0p7_10_0; sp1_lead_lag_23399.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45735
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: evo9734_g_ibs_smh_0p1_0p7_10_0; sp1_lead_lag_23399."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QQQ", "IEF", "SPY", "TLT"]
    trade_symbols = ["SMH", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'SMH', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = []
