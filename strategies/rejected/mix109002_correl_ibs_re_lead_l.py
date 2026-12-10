"""Backlog idea #109002 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp8_correlation_regime_90245; sp1_ibs_reversion_18936; auto13813_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 109002
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp8_correlation_regime_90245; sp1_ibs_reversion_18936; auto13813_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "UPRO", "SPY", "SSO", "TQQQ", "LQD", "IEF"]
    trade_symbols = ["SSO", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'UPRO', 'SPY', 'SSO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 10, 'lookback': 252, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
