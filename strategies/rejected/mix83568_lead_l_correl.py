"""Backlog idea #83568 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto53554_lead_lag; sp2_correlation_regime_34249.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83568
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto53554_lead_lag; sp2_correlation_regime_34249."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["QLD", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF', 'QLD'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
