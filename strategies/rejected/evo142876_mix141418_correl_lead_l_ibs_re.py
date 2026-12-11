"""Backlog idea #142876 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix77728_correlation_regime; sp7_lead_lag_71676; sp1_ibs_reversion_19404 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142876
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix77728_correlation_regime; sp7_lead_lag_71676; sp1_ibs_reversion_19404 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ", "LQD", "TLT", "SHY", "IEF"]
    trade_symbols = ["TQQQ", "QQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'SPY'], 'params': {'leader': 'LQD', 'n': 92, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
