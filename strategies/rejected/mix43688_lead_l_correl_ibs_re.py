"""Backlog idea #43688 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22792; sp1_correlation_regime_28541; sp1_ibs_reversion_20552.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43688
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22792; sp1_correlation_regime_28541; sp1_ibs_reversion_20552."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "SSO", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'GLD', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.3, 'exit': 0.64, 'max_hold': 30, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
