"""Backlog idea #171063 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp7_lead_lag_72368; ix77728_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 171063
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp7_lead_lag_72368; ix77728_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "GLD", "DIA", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'GLD', 'DIA', 'UPRO'], 'params': {'leader': 'LQD', 'n': 355, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
