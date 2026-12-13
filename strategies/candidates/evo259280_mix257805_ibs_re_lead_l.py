"""Backlog idea #259280 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp13_ibs_reversion_154919; sp13_lead_lag_155175 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 259280
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp13_ibs_reversion_154919; sp13_lead_lag_155175 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "HYG", "QQQ", "SHY", "IEF"]
    trade_symbols = ["TQQQ", "SPY", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
