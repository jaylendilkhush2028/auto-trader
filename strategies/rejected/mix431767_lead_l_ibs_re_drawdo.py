"""Backlog idea #431767 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_63_tqqq_shy; sp10_ibs_reversion_115959; ix374711_drawdown_control.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431767
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_63_tqqq_shy; sp10_ibs_reversion_115959; ix374711_drawdown_control."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "SHY", "XLK"]
    trade_symbols = ["TQQQ", "SHY", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['XLK'], 'params': {'max_dd': 0.15, 'reentry': 50, 'n': 403}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
