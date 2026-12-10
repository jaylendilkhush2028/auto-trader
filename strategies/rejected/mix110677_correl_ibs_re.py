"""Backlog idea #110677 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp8_correlation_regime_90841; auto57390_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 110677
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp8_correlation_regime_90841; auto57390_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "SMH", "TQQQ"]
    trade_symbols = ["SMH", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 15, 'lookback': 176, 'q': 0.9, 'trend': 188, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 7, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
