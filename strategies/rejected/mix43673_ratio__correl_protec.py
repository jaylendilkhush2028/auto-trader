"""Backlog idea #43673 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xlf_xlu_50_qld_ief; sp1_correlation_regime_29456; sp3_protective_aa_42052.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43673
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xlf_xlu_50_qld_ief; sp1_correlation_regime_29456; sp3_protective_aa_42052."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLF", "XLU", "QLD", "IEF", "XLK", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "SSO", "TLT", "QQQ", "SMH", "IWM", "SHY"]
    trade_symbols = ["QLD", "IEF", "SSO", "TLT", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLF', 'XLU', 'QLD', 'IEF'], 'params': {'num': 'XLF', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 2, 'n': 316}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
