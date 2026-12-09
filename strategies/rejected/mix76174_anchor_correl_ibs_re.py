"""Backlog idea #76174 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57802_anchor_52w; auto53413_correlation_regime; auto57646_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76174
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57802_anchor_52w; auto53413_correlation_regime; auto57646_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD"]
    trade_symbols = ["TQQQ", "QLD"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'window': 252, 'hist': 'all', 'beta': 0.0, 'mode': 'rank', 'freq': 'D', 'lookback': 756, 'q': 0.4, 'thr': 0.76}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 22, 'lookback': 126, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.175, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
