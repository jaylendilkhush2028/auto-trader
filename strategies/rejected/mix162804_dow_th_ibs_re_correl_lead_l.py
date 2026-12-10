"""Backlog idea #162804 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp13_dow_theory_regime_157884; sp1_ibs_reversion_18936; auto53389_correlation_regime; sp1_lead_lag_22710.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 162804
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp13_dow_theory_regime_157884; sp1_ibs_reversion_18936; auto53389_correlation_regime; sp1_lead_lag_22710."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IYT", "SSO", "IEF", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "GLD", "LQD", "QQQ"]
    trade_symbols = ["SSO", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'dow_theory_regime', 'symbols': ['SPY', 'IYT', 'SSO', 'IEF'], 'params': {'industrials': 'SPY', 'transports': 'IYT', 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 20, 'mode': 'confirm', 'ma': 150, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
