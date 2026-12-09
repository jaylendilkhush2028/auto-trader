"""Backlog idea #45809 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19492; g_lead_lqd_20_tqqq_ief; sp3_seasonal_switch_42595.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45809
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19492; g_lead_lqd_20_tqqq_ief; sp3_seasonal_switch_42595."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "LQD", "TQQQ", "IEF", "SPY"]
    trade_symbols = ["XLK", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.3, 'exit': 0.99, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'seasonal_switch', 'symbols': ['XLK', 'IEF', 'SPY'], 'params': {'risky': ['XLK'], 'safe': ['IEF'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': False}
    overlays = []
