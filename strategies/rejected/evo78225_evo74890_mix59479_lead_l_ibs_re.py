"""Backlog idea #78225 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23087; sp4_ibs_reversion_43713 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78225
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23087; sp4_ibs_reversion_43713 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 8, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
