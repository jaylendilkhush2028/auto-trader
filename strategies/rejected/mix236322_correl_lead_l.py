"""Backlog idea #236322 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp5_correlation_regime_50218; g_lead_xlu_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236322
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp5_correlation_regime_50218; g_lead_xlu_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['XLU', 'QLD', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
