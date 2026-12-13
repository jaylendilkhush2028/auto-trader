"""Backlog idea #380719 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; g_ddc_tqqq_15_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 380719
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; g_ddc_tqqq_15_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
