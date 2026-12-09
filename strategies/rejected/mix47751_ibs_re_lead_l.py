"""Backlog idea #47751 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp4_ibs_reversion_43591; sp1_lead_lag_24221.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47751
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp4_ibs_reversion_43591; sp1_lead_lag_24221."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "LQD", "QQQ", "TLT", "SHY", "QLD"]
    trade_symbols = ["SMH", "QLD", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.105}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'QLD'], 'params': {'leader': 'LQD', 'n': 81, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
