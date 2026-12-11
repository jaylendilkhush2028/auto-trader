"""Backlog idea #142894 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto13813_lead_lag; sp7_ratio_regime_71615; auto53521_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142894
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto13813_lead_lag; sp7_ratio_regime_71615; auto53521_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "XLI", "XLU", "QQQ", "TLT", "DIA", "SMH", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'DIA', 'SMH'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['SMH'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
