"""Backlog idea #183119 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp15_inflation_surge_regime_179463; sp7_lead_lag_72500; sp5_correlation_regime_50049; sp1_ibs_reversion_19255.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 183119
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp15_inflation_surge_regime_179463; sp7_lead_lag_72500; sp5_correlation_regime_50049; sp1_ibs_reversion_19255."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TIP", "IEF", "DBC", "QLD", "XLE", "HYG", "QQQ", "TLT", "SPY", "SHY", "TQQQ", "XLK", "XLF", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QLD", "XLE", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD', 'XLE'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'XLE', 'n': 63, 'signal': 'pct', 'thr': 0.4, 'lookback': 504, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLE']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
