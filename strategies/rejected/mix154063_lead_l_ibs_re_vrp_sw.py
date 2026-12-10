"""Backlog idea #154063 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_63_qld_ief; sp1_ibs_reversion_19404; ix86560_vrp_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 154063
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_63_qld_ief; sp1_ibs_reversion_19404; ix86560_vrp_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "IEF", "TQQQ", "^VIX", "SPY", "SHY"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'SHY'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'n': 12}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
