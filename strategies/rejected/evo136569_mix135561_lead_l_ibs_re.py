"""Backlog idea #136569 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto53483_lead_lag; sp7_ibs_reversion_70098 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 136569
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto53483_lead_lag; sp7_ibs_reversion_70098 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "IEF", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD', 'SPY'], 'params': {'entry': 0.21, 'exit': 0.8, 'max_hold': 20, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD']}], 'risk_parity': True}
    overlays = ['market_trend']
