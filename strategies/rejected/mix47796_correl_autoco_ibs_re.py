"""Backlog idea #47796 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_27972; sp3_autocorr_switch_43166; sp4_ibs_reversion_43600.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47796
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_27972; sp3_autocorr_switch_43166; sp4_ibs_reversion_43600."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "DIA", "SSO", "TLT"]
    trade_symbols = ["QLD", "SSO", "TLT", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 10, 'lookback': 504, 'q': 0.8, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD']}, {'family': 'autocorr_switch', 'symbols': ['DIA', 'SSO', 'TLT'], 'params': {'anchor': 'DIA', 'risk_on': 'SSO', 'risk_off': 'TLT', 'stat': 'vr', 'n': 252, 'band': 0.02, 'trend_n': 100, 'rev_n': 1, 'neutral': 'on', 'freq': 'W', 'k': 10}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.225, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
