"""Backlog idea #57122 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_eem_spy_50_sso_shy; auto53479_correlation_regime; sp1_ibs_reversion_18729.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57122
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_eem_spy_50_sso_shy; auto53479_correlation_regime; sp1_ibs_reversion_18729."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "SPY", "SSO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "QLD"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "QLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 5, 'lookback': 504, 'q': 0.99, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
