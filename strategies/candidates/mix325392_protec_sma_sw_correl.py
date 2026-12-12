"""Backlog idea #325392 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_protective_aa_214144; sp18_sma_switch_213850; sp14_correlation_regime_166957.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325392
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_protective_aa_214144; sp18_sma_switch_213850; sp14_correlation_regime_166957."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "TLT", "SPY", "TQQQ", "GLD", "XLF", "XLE", "XLP", "XLI", "XLU", "XLB", "DIA"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "TLT", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY', 'TLT'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 3, 'protection': 1, 'n': 158}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 162, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
