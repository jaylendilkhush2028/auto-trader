"""Backlog idea #500755 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto490009_ratio_regime; auto490022_ibs_reversion; ix493340_lead_lag | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500755
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto490009_ratio_regime; auto490022_ibs_reversion; ix493340_lead_lag | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "SSO", "SHY", "IEF", "GLD", "TQQQ", "LQD", "XLK", "QQQ"]
    trade_symbols = ["SSO", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'SSO', 'SHY', 'IEF', 'GLD'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 400, 'risk_on': ['SSO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 16, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SMH', 'SPY', 'SHY', 'SSO', 'GLD'], 'params': {'leader': 'LQD', 'n': 189, 'risk_on': ['SSO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend', 'atr_filter'], 'trade_symbols': ['SSO', 'GLD']}], 'risk_parity': False}
    overlays = ['market_trend']
