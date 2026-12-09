"""Backlog idea #47830 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23021; sp1_correlation_regime_29388.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47830
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23021; sp1_correlation_regime_29388."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    trade_symbols = ["UPRO", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'UPRO'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 10, 'lookback': 504, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
