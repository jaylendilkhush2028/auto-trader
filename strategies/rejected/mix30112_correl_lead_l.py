"""Backlog idea #30112 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_correlation_regime_29433; g_lead_xhb_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30112
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_correlation_regime_29433; g_lead_xhb_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "GLD", "XHB", "TQQQ", "SHY"]
    trade_symbols = ["SMH", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 10, 'lookback': 252, 'q': 0.8, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'lead_lag', 'symbols': ['XHB', 'TQQQ', 'SHY'], 'params': {'leader': 'XHB', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
