"""Backlog idea #45751 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_19141; sp1_correlation_regime_28886.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45751
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_19141; sp1_correlation_regime_28886."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SHY"]
    trade_symbols = ["QLD", "UPRO", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 30, 'lookback': 126, 'q': 0.8, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
