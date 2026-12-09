"""Backlog idea #86964 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto57725_ibs_reversion; sp1_lead_lag_23556 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 86964
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto57725_ibs_reversion; sp1_lead_lag_23556 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "HYG", "QQQ", "IEF", "SPY", "TQQQ"]
    trade_symbols = ["QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['crash_vol', 'market_trend']
