"""Backlog idea #262412 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp13_lead_lag_156029; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 262412
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp13_lead_lag_156029; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
