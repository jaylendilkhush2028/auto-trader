"""Backlog idea #438276 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_63_tqqq_shy; ix379977_ibs_reversion; sp23_seasonal_switch_432536.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438276
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_63_tqqq_shy; ix379977_ibs_reversion; sp23_seasonal_switch_432536."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "QQQ", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.09, 'exit': 0.56, 'max_hold': 12, 'trend': 0}, 'overlays': ['scale_out', 'time_exit'], 'trade_symbols': None}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'GLD', 'SHY'], 'params': {'risky': ['QQQ'], 'safe': ['IEF'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
