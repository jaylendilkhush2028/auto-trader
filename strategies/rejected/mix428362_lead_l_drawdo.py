"""Backlog idea #428362 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_63_qld_shy; g_ddc_qld_15_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428362
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_63_qld_shy; g_ddc_qld_15_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'drawdown_control', 'symbols': ['QLD'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
