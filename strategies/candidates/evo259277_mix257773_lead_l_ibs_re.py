"""Backlog idea #259277 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp13_lead_lag_155405; sp13_ibs_reversion_154897 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 259277
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp13_lead_lag_155405; sp13_ibs_reversion_154897 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SHY", "TLT", "XLK", "SPY"]
    trade_symbols = ["XLK", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SHY', 'TLT', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.16, 'exit': 0.693, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
