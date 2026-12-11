"""Backlog idea #142951 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_70751; auto57552_correlation_regime; sp1_lead_lag_23087 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142951
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_70751; auto57552_correlation_regime; sp1_lead_lag_23087 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SSO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "SPY", "HYG", "QQQ", "SHY", "TLT"]
    trade_symbols = ["SSO", "TQQQ", "GLD", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.2, 'exit': 0.4, 'max_hold': 10, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = ['market_trend']
