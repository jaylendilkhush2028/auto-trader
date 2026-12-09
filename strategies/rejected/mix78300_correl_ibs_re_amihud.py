"""Backlog idea #78300 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp5_correlation_regime_49975; sp1_ibs_reversion_19308; sp6_amihud_regime_66628.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78300
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp5_correlation_regime_49975; sp1_ibs_reversion_19308; sp6_amihud_regime_66628."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "QLD", "TQQQ", "IWM", "GLD", "UPRO"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "UPRO", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 13, 'lookback': 252, 'q': 0.9, 'trend': 105, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 4, 'lookback': 504, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 3}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = []
