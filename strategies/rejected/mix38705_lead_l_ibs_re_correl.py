"""Backlog idea #38705 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22653; sp1_ibs_reversion_19438; sp1_correlation_regime_29287.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38705
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22653; sp1_ibs_reversion_19438; sp1_correlation_regime_29287."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "XLK", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["XLK", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.4, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 30, 'lookback': 126, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
