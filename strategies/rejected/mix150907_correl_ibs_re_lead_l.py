"""Backlog idea #150907 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix77728_correlation_regime; sp1_ibs_reversion_21269; sp1_lead_lag_22710.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 150907
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix77728_correlation_regime; sp1_ibs_reversion_21269; sp1_lead_lag_22710."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ", "LQD", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
