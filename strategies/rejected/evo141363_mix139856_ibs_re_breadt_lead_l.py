"""Backlog idea #141363 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20639; sp8_breadth_regime_89970; sp7_lead_lag_71402 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141363
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20639; sp8_breadth_regime_89970; sp7_lead_lag_71402 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK", "DIA", "HYG", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'DIA', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 90, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['market_trend']
