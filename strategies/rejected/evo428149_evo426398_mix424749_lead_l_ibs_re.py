"""Backlog idea #428149 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix360467_lead_lag; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428149
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix360467_lead_lag; sp10_ibs_reversion_115959 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "IEF", "TLT", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT'], 'params': {'leader': 'LQD', 'n': 95, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
