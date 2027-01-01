"""Backlog idea #439851 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix378337_lead_lag | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 439851
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp10_ibs_reversion_115959; ix378337_lead_lag | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "XLK", "SHY", "SPY", "TLT"]
    trade_symbols = ["TQQQ", "XLK", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'TLT'], 'params': {'leader': 'LQD', 'n': 113, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['XLK', 'TLT']}], 'risk_parity': False}
    overlays = ['crash_vol']
