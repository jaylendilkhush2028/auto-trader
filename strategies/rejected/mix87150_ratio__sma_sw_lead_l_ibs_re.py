"""Backlog idea #87150 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix86579_ratio_regime; sp6_sma_switch_62804; sp1_lead_lag_23587; sp1_ibs_reversion_19699.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87150
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix86579_ratio_regime; sp6_sma_switch_62804; sp1_lead_lag_23587; sp1_ibs_reversion_19699."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SPY", "GLD", "SHY", "TQQQ", "TLT", "QQQ", "IEF", "LQD", "XLK"]
    trade_symbols = ["TQQQ", "TLT", "QQQ", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'SHY', 'TQQQ', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 312, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol', 'atr_filter'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'TLT', 'IEF', 'SHY', 'GLD'], 'params': {'on': 'QQQ', 'n': 188, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'TQQQ', 'TLT', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
