"""Backlog idea #39546 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_23715; g_ratio_xli_xlu_200_sso_shy; sp1_correlation_regime_28449.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39546
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_23715; g_ratio_xli_xlu_200_sso_shy; sp1_correlation_regime_28449."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "XLY", "QLD", "XLI", "XLU", "SSO", "XLK", "XLF", "XLE", "XLV", "XLP", "XLB", "TLT"]
    trade_symbols = ["QLD", "SHY", "SSO", "QQQ", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'XLY', 'QLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SSO', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
