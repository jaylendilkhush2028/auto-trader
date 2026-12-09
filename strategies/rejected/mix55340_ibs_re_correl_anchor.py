"""Backlog idea #55340 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix54644_ibs_reversion; sp5_correlation_regime_50114; sp2_anchor_52w_37839.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55340
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix54644_ibs_reversion; sp5_correlation_regime_50114; sp2_anchor_52w_37839."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SSO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "GLD", "IEF", "UPRO", "IWM", "QLD"]
    trade_symbols = ["SSO", "UPRO", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.28, 'exit': 0.99, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'IEF', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 30, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'QLD', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'window': 252, 'hist': 'all', 'beta': 0.25, 'mode': 'rank', 'freq': 'W', 'lookback': 756, 'q': 0.3}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
