"""Backlog idea #122707 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_63547; sp1_lead_lag_23587; sp1_ibs_reversion_20738.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 122707
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_63547; sp1_lead_lag_23587; sp1_ibs_reversion_20738."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "SHY", "LQD", "XLK", "IEF", "TQQQ", "TLT", "SPY"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'SHY'], 'params': {'on': 'QQQ', 'n': 180, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'TQQQ', 'TLT', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 18, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
