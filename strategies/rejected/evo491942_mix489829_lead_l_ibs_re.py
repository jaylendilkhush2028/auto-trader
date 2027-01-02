"""Backlog idea #491942 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto486014_lead_lag; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 491942
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto486014_lead_lag; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QLD", "IEF", "TLT", "TQQQ", "SPY"]
    trade_symbols = ["QLD", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF', 'TLT'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['QLD'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
