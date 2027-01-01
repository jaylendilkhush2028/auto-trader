"""Backlog idea #431698 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix372900_lead_lag | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431698
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix372900_lead_lag | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "IEF", "SHY", "DIA", "TLT", "SPY"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'DIA', 'TQQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = ['market_trend']
