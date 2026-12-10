"""Backlog idea #186243 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp15_inflation_surge_regime_179834; sp7_semivariance_regime_74790; auto53389_correlation_regime; sp1_ibs_reversion_19255.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 186243
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp15_inflation_surge_regime_179834; sp7_semivariance_regime_74790; auto53389_correlation_regime; sp1_ibs_reversion_19255."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TIP", "IEF", "DBC", "XLK", "IWM", "TQQQ", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT"]
    trade_symbols = ["XLK", "TIP", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'XLK'], 'params': {'gauge': 'both', 'growth': 'XLK', 'hedge': 'TIP', 'n': 63, 'signal': 'pct', 'thr': 0.4, 'lookback': 756, 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'TIP']}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 756, 'q': 0.6, 'mode': 'switch', 'target': 0.2, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
