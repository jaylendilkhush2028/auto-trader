"""Backlog idea #76145 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21602; ix60610_correlation_regime; auto53372_ibs_reversion | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76145
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_21602; ix60610_correlation_regime; auto53372_ibs_reversion | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SSO", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "SMH", "TQQQ", "SPY"]
    trade_symbols = ["QLD", "IEF", "SMH", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SSO', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'SSO', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 15, 'lookback': 151, 'q': 0.85, 'trend': 225, 'freq': 'D'}, 'overlays': ['atr_filter'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['kelly'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
